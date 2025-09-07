"""
NextStep Career Guidance RAG System
Combines local knowledge base with real-time web search and Gemini AI
"""

import os
import json
import logging
import requests
from typing import List, Dict, Any, Optional
from datetime import datetime
import chromadb
from chromadb.config import Settings
import google.generativeai as genai
from sentence_transformers import SentenceTransformer
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import markdown2

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ConversationState:
    """Manages conversation state and flow"""
    
    STAGES = {
        'GREETING': 'greeting',
        'EDUCATION_INFO': 'education_info',
        'INTERESTS': 'interests',
        'EXPERIENCE': 'experience',
        'PATH_SUGGESTION': 'path_suggestion',
        'COMPLETED': 'completed'
    }
    
    def __init__(self):
        self.current_stage = self.STAGES['GREETING']
        self.user_data = {
            'education_level': None,
            'current_class': None,
            'stream': None,
            'interests': [],
            'experience': None,
            'previous_education': []
        }
        self.conversation_history = []
    
    def update_user_data(self, key: str, value: Any):
        """Update user data and advance conversation stage if needed"""
        self.user_data[key] = value
        self._advance_stage()
    
    def _advance_stage(self):
        """Advance to next conversation stage based on collected data"""
        if self.current_stage == self.STAGES['GREETING'] and self.user_data.get('education_level'):
            self.current_stage = self.STAGES['EDUCATION_INFO']
        elif self.current_stage == self.STAGES['EDUCATION_INFO'] and (
            self.user_data.get('current_class') or self.user_data.get('stream')
        ):
            self.current_stage = self.STAGES['INTERESTS']
        elif self.current_stage == self.STAGES['INTERESTS'] and self.user_data.get('interests'):
            self.current_stage = self.STAGES['EXPERIENCE']
        elif self.current_stage == self.STAGES['EXPERIENCE'] and self.user_data.get('experience') is not None:
            self.current_stage = self.STAGES['PATH_SUGGESTION']

class NextStepRAG:
    """RAG system for NextStep Career Guidance Bot"""
    
    def __init__(self, knowledge_base_paths: List[str], gemini_api_key: str = None):
        """Initialize the RAG system"""
        self.knowledge_base_paths = knowledge_base_paths
        
        # Initialize Gemini AI
        self.gemini_api_key = gemini_api_key or os.getenv('GEMINI_API_KEY')
        if self.gemini_api_key:
            genai.configure(api_key=self.gemini_api_key)
            self.gemini_model = genai.GenerativeModel('gemini-1.5-flash')
        else:
            logger.warning("Gemini API key not found. Web search will be limited.")
            self.gemini_model = None
        
        # Initialize sentence transformer for embeddings
        self.embedder = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Initialize ChromaDB for vector storage
        self.chroma_client = chromadb.PersistentClient(path="./vectordb")
        self.collection = self._initialize_collection()
        
        # Load and index knowledge base
        self._load_knowledge_base()
        
        # Conversation states storage
        self.conversations = {}
        
        # Feedback storage
        self.feedback_file = "./web/chat_data/feedback_data.json"
        os.makedirs(os.path.dirname(self.feedback_file), exist_ok=True)
        
    def _initialize_collection(self):
        """Initialize or get existing ChromaDB collection"""
        try:
            collection = self.chroma_client.get_collection("nextstep_knowledge")
            logger.info("Loaded existing knowledge collection")
        except:
            collection = self.chroma_client.create_collection(
                name="nextstep_knowledge",
                metadata={"hnsw:space": "cosine"}
            )
            logger.info("Created new knowledge collection")
        return collection
        
    def _load_knowledge_base(self):
        """Load knowledge base files into vector database"""
        try:
            # Check if collection already has data
            count = self.collection.count()
            if count > 0:
                logger.info(f"Knowledge base already loaded with {count} documents")
                return
                
            documents = []
            metadatas = []
            ids = []
            
            for kb_path in self.knowledge_base_paths:
                if os.path.exists(kb_path):
                    with open(kb_path, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        
                    # Process JSON data recursively
                    doc_id = 0
                    for key, value in data.items():
                        processed_docs = self._process_json_recursively(key, value, kb_path)
                        for doc in processed_docs:
                            documents.append(doc['text'])
                            metadatas.append(doc['metadata'])
                            ids.append(f"{os.path.basename(kb_path)}_{doc_id}")
                            doc_id += 1
                            
            if documents:
                # Generate embeddings and store in ChromaDB
                embeddings = self.embedder.encode(documents).tolist()
                self.collection.add(
                    documents=documents,
                    embeddings=embeddings,
                    metadatas=metadatas,
                    ids=ids
                )
                logger.info(f"Loaded {len(documents)} documents into knowledge base")
            else:
                logger.warning("No documents found to load")
                
        except Exception as e:
            logger.error(f"Error loading knowledge base: {e}")
            
    def _process_json_recursively(self, key: str, value: Any, source: str, path: str = "") -> List[Dict]:
        """Recursively process JSON data to create searchable documents"""
        documents = []
        current_path = f"{path}/{key}" if path else key
        
        if isinstance(value, dict):
            # Create a document for the current level
            text_parts = [f"Topic: {key}"]
            
            # Add direct string values
            for k, v in value.items():
                if isinstance(v, (str, int, float)):
                    text_parts.append(f"{k}: {v}")
                elif isinstance(v, list) and all(isinstance(item, str) for item in v):
                    text_parts.append(f"{k}: {', '.join(v)}")
                    
            if len(text_parts) > 1:  # Only add if there's content beyond the topic
                documents.append({
                    'text': ' | '.join(text_parts),
                    'metadata': {
                        'source': source,
                        'topic': key,
                        'path': current_path,
                        'type': 'topic_overview'
                    }
                })
            
            # Recursively process nested items
            for k, v in value.items():
                if isinstance(v, (dict, list)):
                    documents.extend(self._process_json_recursively(k, v, source, current_path))
                    
        elif isinstance(value, list):
            for i, item in enumerate(value):
                if isinstance(item, dict):
                    documents.extend(self._process_json_recursively(f"{key}_{i}", item, source, current_path))
                elif isinstance(item, str):
                    documents.append({
                        'text': f"{key}: {item}",
                        'metadata': {
                            'source': source,
                            'topic': key,
                            'path': current_path,
                            'type': 'list_item'
                        }
                    })
        
        return documents
        
    def search_knowledge_base(self, query: str, n_results: int = 5) -> List[Dict]:
        """Search the local knowledge base"""
        try:
            query_embedding = self.embedder.encode([query]).tolist()
            results = self.collection.query(
                query_embeddings=query_embedding,
                n_results=n_results
            )
            
            formatted_results = []
            for i in range(len(results['documents'][0])):
                formatted_results.append({
                    'text': results['documents'][0][i],
                    'metadata': results['metadatas'][0][i],
                    'distance': results['distances'][0][i] if 'distances' in results else 0
                })
                
            return formatted_results
        except Exception as e:
            logger.error(f"Error searching knowledge base: {e}")
            return []
            
    def web_search(self, query: str, num_results: int = 3) -> List[Dict]:
        """Perform web search for real-time information"""
        try:
            # Use DuckDuckGo search (no API key required)
            search_url = "https://duckduckgo.com/html/"
            params = {'q': f"{query} career guidance education India"}
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(search_url, params=params, headers=headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            results = []
            search_results = soup.find_all('div', class_='result__body')[:num_results]
            
            for result in search_results:
                title_elem = result.find('a', class_='result__a')
                snippet_elem = result.find('a', class_='result__snippet')
                
                if title_elem and snippet_elem:
                    title = title_elem.get_text().strip()
                    snippet = snippet_elem.get_text().strip()
                    url = title_elem.get('href', '')
                    
                    results.append({
                        'title': title,
                        'snippet': snippet,
                        'url': url,
                        'source': 'web_search'
                    })
                    
            return results
        except Exception as e:
            logger.error(f"Error in web search: {e}")
            return []
            
    def generate_response(self, query: str, user_context: Dict = None) -> Dict:
        """Generate response using RAG system"""
        try:
            # Search local knowledge base
            kb_results = self.search_knowledge_base(query, n_results=5)
            
            # Determine if web search is needed
            needs_web_search = self._needs_web_search(query, kb_results)
            
            web_results = []
            if needs_web_search:
                web_results = self.web_search(query, num_results=3)
            
            # Prepare context for Gemini
            context = self._prepare_context(kb_results, web_results, user_context)
            
            # Generate response with Gemini
            if self.gemini_model:
                response = self._generate_with_gemini(query, context)
            else:
                response = self._generate_fallback_response(query, context)
                
            return {
                'response': response,
                'sources': {
                    'knowledge_base': len(kb_results),
                    'web_search': len(web_results)
                },
                'context_used': context[:500] + "..." if len(context) > 500 else context,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return {
                'response': "I apologize, but I'm experiencing technical difficulties. Please try rephrasing your question.",
                'sources': {'knowledge_base': 0, 'web_search': 0},
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
    
    def chat_with_conversation_flow(self, session_id: str, user_message: str) -> Dict:
        """Handle chat with conversational flow for career guidance"""
        # Get or create conversation state
        if session_id not in self.conversations:
            self.conversations[session_id] = ConversationState()
        
        conversation = self.conversations[session_id]
        conversation.conversation_history.append({
            'role': 'user',
            'message': user_message,
            'timestamp': datetime.now().isoformat()
        })
        
        # Extract information from user message and update state
        self._extract_user_info(user_message, conversation)
        
        # Generate appropriate response based on conversation stage
        response_data = self._generate_stage_appropriate_response(conversation, user_message)
        
        # Convert markdown to HTML
        if 'response' in response_data:
            response_data['response_html'] = markdown2.markdown(
                response_data['response'], 
                extras=['fenced-code-blocks', 'tables', 'break-on-newline']
            )
        
        # Store conversation history
        conversation.conversation_history.append({
            'role': 'assistant',
            'message': response_data['response'],
            'stage': conversation.current_stage,
            'timestamp': datetime.now().isoformat()
        })
        
        return response_data
    
    def _extract_user_info(self, message: str, conversation: ConversationState):
        """Extract and update user information from message"""
        message_lower = message.lower()
        
        # Extract education level
        if not conversation.user_data.get('education_level'):
            if any(term in message_lower for term in ['10th', 'tenth', 'class 10']):
                conversation.update_user_data('education_level', '10th')
                conversation.update_user_data('current_class', '10th')
            elif any(term in message_lower for term in ['12th', 'twelfth', 'class 12']):
                conversation.update_user_data('education_level', '12th')
                conversation.update_user_data('current_class', '12th')
            elif any(term in message_lower for term in ['college', 'graduation', 'degree', 'university']):
                conversation.update_user_data('education_level', 'college')
            elif any(term in message_lower for term in ['working', 'job', 'employed', 'career change']):
                conversation.update_user_data('education_level', 'working')
        
        # Extract stream information
        if not conversation.user_data.get('stream'):
            if any(term in message_lower for term in ['science', 'pcm', 'pcb', 'pcmb']):
                conversation.update_user_data('stream', 'science')
            elif any(term in message_lower for term in ['commerce', 'business']):
                conversation.update_user_data('stream', 'commerce')
            elif any(term in message_lower for term in ['arts', 'humanities']):
                conversation.update_user_data('stream', 'arts')
        
        # Extract interests
        interests_keywords = {
            'technology': ['technology', 'programming', 'coding', 'software', 'computer'],
            'medicine': ['medicine', 'doctor', 'healthcare', 'medical'],
            'business': ['business', 'management', 'finance', 'marketing'],
            'engineering': ['engineering', 'mechanical', 'civil', 'electrical'],
            'creative': ['art', 'design', 'creative', 'music', 'writing']
        }
        
        detected_interests = []
        for interest, keywords in interests_keywords.items():
            if any(keyword in message_lower for keyword in keywords):
                detected_interests.append(interest)
        
        if detected_interests:
            current_interests = conversation.user_data.get('interests', [])
            conversation.update_user_data('interests', list(set(current_interests + detected_interests)))
        
        # Extract experience level
        if conversation.user_data.get('experience') is None:
            if any(term in message_lower for term in ['beginner', 'new', 'just starting', 'no experience']):
                conversation.update_user_data('experience', 'beginner')
            elif any(term in message_lower for term in ['some experience', 'intermediate', 'few years']):
                conversation.update_user_data('experience', 'intermediate')
            elif any(term in message_lower for term in ['experienced', 'expert', 'many years']):
                conversation.update_user_data('experience', 'experienced')
    
    def _generate_stage_appropriate_response(self, conversation: ConversationState, user_message: str) -> Dict:
        """Generate response appropriate for current conversation stage"""
        stage = conversation.current_stage
        user_data = conversation.user_data
        
        if stage == ConversationState.STAGES['GREETING']:
            return self._handle_greeting_stage(conversation, user_message)
        elif stage == ConversationState.STAGES['EDUCATION_INFO']:
            return self._handle_education_stage(conversation, user_message)
        elif stage == ConversationState.STAGES['INTERESTS']:
            return self._handle_interests_stage(conversation, user_message)
        elif stage == ConversationState.STAGES['EXPERIENCE']:
            return self._handle_experience_stage(conversation, user_message)
        elif stage == ConversationState.STAGES['PATH_SUGGESTION']:
            return self._handle_path_suggestion_stage(conversation, user_message)
        else:
            return self.generate_response(user_message, user_data)
    
    def _handle_greeting_stage(self, conversation: ConversationState, message: str) -> Dict:
        """Handle greeting and initial education level collection"""
        if conversation.user_data.get('education_level'):
            edu_level = conversation.user_data['education_level']
            response = f"""
Hello! I'm your NextStep Career Guidance Assistant. 🌟

I see you're currently in **{edu_level}**. That's great! I'm here to help you explore the best career paths based on your interests and goals.

To provide you with personalized guidance, could you tell me a bit more about your current academic situation? For example:
- What subjects are you studying?
- Which stream are you in (if applicable)?
- Are there any specific fields that interest you?
            """
        else:
            response = """
Hello! 👋 Welcome to NextStep Career Guidance! 

I'm here to help you discover the perfect career path based on your education, interests, and goals. 

To get started, could you tell me about your current education level? For example:
- Are you in 10th grade looking at stream options?
- Are you in 12th grade planning for college?
- Are you in college exploring career options?
- Are you working and considering a career change?
            """
        
        return {
            'response': response.strip(),
            'stage': conversation.current_stage,
            'next_expected': 'education_details'
        }
    
    def _handle_education_stage(self, conversation: ConversationState, message: str) -> Dict:
        """Handle detailed education information collection"""
        edu_level = conversation.user_data.get('education_level')
        stream = conversation.user_data.get('stream')
        
        if stream:
            response = f"""
Perfect! You're in **{edu_level}** with **{stream}** stream. 

Now I'd love to learn about your interests and passions! This will help me suggest the most suitable career paths for you.

Could you tell me:
- What subjects do you enjoy the most?
- What activities or topics make you excited?
- Do you prefer working with people, technology, creativity, or problem-solving?
            """
        else:
            response = f"""
Great! You're in **{edu_level}**. 

To give you the best career guidance, I need to understand your academic background better:

- Which stream or subjects are you currently studying?
- What are your favorite subjects?
- Are you more inclined towards Science, Commerce, Arts, or Technical fields?
            """
        
        return {
            'response': response.strip(),
            'stage': conversation.current_stage,
            'next_expected': 'interests'
        }
    
    def _handle_interests_stage(self, conversation: ConversationState, message: str) -> Dict:
        """Handle interests collection"""
        interests = conversation.user_data.get('interests', [])
        
        if interests:
            response = f"""
Excellent! I can see you're interested in **{', '.join(interests)}**. 

One more thing - what's your experience level in these areas?

- Are you a beginner just starting to explore these fields?
- Do you have some experience through projects, internships, or coursework?
- Are you already experienced and looking to advance further?

This will help me suggest the most appropriate career paths and next steps for you.
            """
        else:
            response = """
I'd love to understand your interests better to provide personalized career guidance.

Could you share:
- What subjects or activities excite you the most?
- Do you enjoy working with technology, helping people, being creative, solving problems, or leading teams?
- Are there any specific fields you've always been curious about?
- What do you enjoy doing in your free time?
            """
        
        return {
            'response': response.strip(),
            'stage': conversation.current_stage,
            'next_expected': 'experience'
        }
    
    def _handle_experience_stage(self, conversation: ConversationState, message: str) -> Dict:
        """Handle experience level collection"""
        experience = conversation.user_data.get('experience')
        
        if experience:
            response = """
Perfect! Now I have all the information I need to provide you with personalized career guidance. 

Let me analyze your profile and suggest the best career paths for you based on:
- Your educational background
- Your interests and passions
- Your experience level

Give me a moment to generate customized recommendations for you... 🔍
            """
            
            # Move to path suggestion stage
            conversation.current_stage = ConversationState.STAGES['PATH_SUGGESTION']
            
        else:
            response = """
To provide the most relevant career guidance, I need to understand your experience level:

- **Beginner**: Just starting to explore, no prior experience
- **Intermediate**: Some experience through school projects, online courses, or basic exposure
- **Experienced**: Significant experience through internships, work, or advanced studies

Which category best describes your current level in your areas of interest?
            """
        
        return {
            'response': response.strip(),
            'stage': conversation.current_stage,
            'next_expected': 'path_suggestions'
        }
    
    def _handle_path_suggestion_stage(self, conversation: ConversationState, message: str) -> Dict:
        """Generate personalized career path suggestions"""
        user_data = conversation.user_data
        
        # Create a detailed query for knowledge base search
        query_parts = []
        if user_data.get('education_level'):
            query_parts.append(f"after {user_data['education_level']}")
        if user_data.get('stream'):
            query_parts.append(f"{user_data['stream']} stream")
        if user_data.get('interests'):
            query_parts.append(f"interested in {', '.join(user_data['interests'])}")
        
        query = " ".join(query_parts) + " career options"
        
        # Generate comprehensive response using RAG
        result = self.generate_response(query, user_data)
        
        # Enhance the response with structured format
        enhanced_response = f"""
# 🎯 Personalized Career Recommendations

Based on your profile:
- **Education**: {user_data.get('education_level', 'Not specified')}
- **Stream**: {user_data.get('stream', 'Not specified')}
- **Interests**: {', '.join(user_data.get('interests', [])) or 'Not specified'}
- **Experience**: {user_data.get('experience', 'Not specified')}

{result['response']}

---

💡 **What's Next?**
- Would you like more details about any specific career path?
- Do you need information about entrance exams or admission processes?
- Are you interested in salary ranges and job market trends?

Feel free to ask me anything about your career journey! 🚀
        """
        
        return {
            'response': enhanced_response.strip(),
            'stage': conversation.current_stage,
            'sources': result.get('sources', {}),
            'user_profile_complete': True
        }
            
    def _needs_web_search(self, query: str, kb_results: List[Dict]) -> bool:
        """Determine if web search is needed based on query and KB results"""
        # Check if KB results are sufficient (high relevance)
        if kb_results and len(kb_results) > 0:
            avg_distance = sum(r.get('distance', 1) for r in kb_results) / len(kb_results)
            if avg_distance < 0.5:  # Good match in knowledge base
                return False
                
        # Keywords that might need current information
        current_info_keywords = [
            'latest', 'current', 'new', 'recent', 'today', '2024', '2025',
            'admission', 'entrance exam dates', 'cutoff', 'fees', 'placement'
        ]
        
        return any(keyword in query.lower() for keyword in current_info_keywords)
        
    def _prepare_context(self, kb_results: List[Dict], web_results: List[Dict], user_context: Dict = None) -> str:
        """Prepare context for LLM generation"""
        context_parts = []
        
        # Add user context
        if user_context:
            context_parts.append("User Profile:")
            if user_context.get('education_level'):
                context_parts.append(f"- Education Level: {user_context['education_level']}")
            if user_context.get('interests'):
                context_parts.append(f"- Interests: {user_context['interests']}")
            if user_context.get('experience'):
                context_parts.append(f"- Experience: {user_context['experience']}")
            context_parts.append("")
            
        # Add knowledge base results
        if kb_results:
            context_parts.append("Relevant Information from Knowledge Base:")
            for i, result in enumerate(kb_results[:3], 1):
                context_parts.append(f"{i}. {result['text']}")
            context_parts.append("")
            
        # Add web search results
        if web_results:
            context_parts.append("Current Information from Web Search:")
            for i, result in enumerate(web_results, 1):
                context_parts.append(f"{i}. {result['title']}: {result['snippet']}")
            context_parts.append("")
            
        return "\n".join(context_parts)
        
    def _generate_with_gemini(self, query: str, context: str) -> str:
        """Generate response using Gemini AI"""
        prompt = f"""You are NextStep, an expert career guidance counselor for Indian students. 
        
Use the following context to provide helpful, accurate, and personalized career guidance:

{context}

User Question: {query}

Guidelines:
1. Provide specific, actionable advice
2. Include relevant exam names, college options, and career paths
3. Mention approximate salary ranges and growth prospects
4. Be encouraging and supportive
5. If information is from web search, mention it's current/latest info
6. Keep response concise but comprehensive (200-400 words)

Response:"""

        try:
            response = self.gemini_model.generate_content(prompt)
            return response.text
        except Exception as e:
            logger.error(f"Gemini generation error: {e}")
            return self._generate_fallback_response(query, context)
            
    def _generate_fallback_response(self, query: str, context: str) -> str:
        """Generate fallback response when Gemini is not available"""
        if context:
            return f"""Based on the available information:

{context}

For the query: "{query}"

I recommend consulting with a career counselor for personalized guidance. The information above should help you get started with your research."""
        else:
            return "I understand you're asking about career guidance. While I don't have specific information available right now, I recommend consulting with a career counselor or visiting official education websites for the most current information."
            
    def store_feedback(self, query: str, response: str, user_feedback: Dict, session_id: str = None):
        """Store user feedback for continuous improvement"""
        try:
            feedback_data = {
                'timestamp': datetime.now().isoformat(),
                'session_id': session_id,
                'query': query,
                'response': response,
                'feedback': user_feedback,
                'response_quality': user_feedback.get('quality'),  # 'helpful' or 'not_helpful'
                'user_rating': user_feedback.get('rating'),  # 1-5 scale
                'user_comment': user_feedback.get('comment', ''),
                'improvement_areas': user_feedback.get('improvements', [])
            }
            
            # Load existing feedback
            if os.path.exists(self.feedback_file):
                with open(self.feedback_file, 'r', encoding='utf-8') as f:
                    all_feedback = json.load(f)
            else:
                all_feedback = []
                
            # Add new feedback
            all_feedback.append(feedback_data)
            
            # Save updated feedback
            with open(self.feedback_file, 'w', encoding='utf-8') as f:
                json.dump(all_feedback, f, indent=2, ensure_ascii=False)
                
            logger.info(f"Stored feedback for session {session_id}")
            
        except Exception as e:
            logger.error(f"Error storing feedback: {e}")
            
    def get_feedback_stats(self) -> Dict:
        """Get feedback statistics for model improvement insights"""
        try:
            if not os.path.exists(self.feedback_file):
                return {'total_feedback': 0, 'average_rating': 0, 'helpful_percentage': 0}
                
            with open(self.feedback_file, 'r', encoding='utf-8') as f:
                feedback_data = json.load(f)
                
            total_feedback = len(feedback_data)
            helpful_count = sum(1 for fb in feedback_data if fb.get('feedback', {}).get('quality') == 'helpful')
            ratings = [fb.get('feedback', {}).get('rating', 0) for fb in feedback_data if fb.get('feedback', {}).get('rating')]
            
            return {
                'total_feedback': total_feedback,
                'helpful_count': helpful_count,
                'helpful_percentage': (helpful_count / total_feedback * 100) if total_feedback > 0 else 0,
                'average_rating': sum(ratings) / len(ratings) if ratings else 0,
                'total_ratings': len(ratings)
            }
            
        except Exception as e:
            logger.error(f"Error getting feedback stats: {e}")
            return {'error': str(e)}

# Initialize RAG system (to be used by Flask app)
def initialize_rag_system():
    """Initialize the RAG system with knowledge bases"""
    knowledge_bases = [
        '../comprehensive_knowledge_base.json',
        '../education_knowledge_base.json'
    ]
    
    return NextStepRAG(knowledge_bases)
