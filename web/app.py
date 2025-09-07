from flask import Flask, render_template, request, jsonify, session
import requests
import uuid
import json
import os
import logging
from datetime import datetime
from rag_system import initialize_rag_system
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'your-secret-key-here')

# Configuration
RASA_SERVER_URL = "http://localhost:5005/webhooks/rest/webhook"
DATA_DIR = "chat_data"
USE_RAG_SYSTEM = True  # Toggle between Rasa and RAG

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)

# Initialize RAG system
print("🤖 Initializing NextStep RAG System...")
try:
    rag_system = initialize_rag_system()
    print("✅ RAG System initialized successfully!")
except Exception as e:
    print(f"❌ Error initializing RAG system: {e}")
    rag_system = None
    USE_RAG_SYSTEM = False

@app.route('/')
def index():
    """Main chat interface"""
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
        session['conversation'] = []
    return render_template('chat.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages with RAG system and conversational flow"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        session_id = session.get('session_id')
        
        if USE_RAG_SYSTEM and rag_system:
            # Use RAG system with conversational flow
            rag_response = rag_system.chat_with_conversation_flow(session_id, user_message)
            
            bot_message = rag_response['response']
            bot_message_html = rag_response.get('response_html', bot_message)
            
            # Store conversation
            conversation_entry = {
                'timestamp': datetime.now().isoformat(),
                'user_message': user_message,
                'bot_response': bot_message,
                'bot_response_html': bot_message_html,
                'stage': rag_response.get('stage', 'unknown'),
                'sources': rag_response.get('sources', {}),
                'method': 'rag_conversational',
                'session_id': session_id,
                'feedback': None
            }
            
            # Save conversation to session
            if 'conversation' not in session:
                session['conversation'] = []
            session['conversation'].append(conversation_entry)
            
            # Save to file
            save_conversation(session_id, conversation_entry)
            
            return jsonify({
                'response': bot_message_html,  # Send HTML for better rendering
                'stage': rag_response.get('stage'),
                'sources': rag_response.get('sources', {}),
                'timestamp': conversation_entry['timestamp']
            })
            
        else:
            # Fallback to Rasa system
            rasa_payload = {
                "sender": session_id,
                "message": user_message
            }
            
            try:
                response = requests.post(RASA_SERVER_URL, json=rasa_payload, timeout=10)
                
                if response.status_code == 200:
                    bot_responses = response.json()
                    
                    # Extract bot message
                    if bot_responses:
                        bot_message = bot_responses[0].get('text', 'I apologize, but I encountered an error processing your request.')
                    else:
                        bot_message = "I'm sorry, I didn't understand that. Could you please rephrase your question?"
                        
                    conversation_entry = {
                        'timestamp': datetime.now().isoformat(),
                        'user_message': user_message,
                        'bot_response': bot_message,
                        'method': 'rasa',
                        'session_id': session_id,
                        'feedback': None
                    }
                else:
                    bot_message = "I'm experiencing technical difficulties. Please try again later."
                    conversation_entry = {
                        'timestamp': datetime.now().isoformat(),
                        'user_message': user_message,
                        'bot_response': bot_message,
                        'method': 'error',
                        'session_id': session_id,
                        'feedback': None
                    }
            except requests.exceptions.RequestException:
                # Rasa server not available, use RAG as fallback
                if rag_system:
                    user_context = {
                        'education_level': session.get('education_level'),
                        'interests': session.get('interests'),
                        'experience': session.get('experience')
                    }
                    
                    rag_response = rag_system.generate_response(user_message, user_context)
                    bot_message = rag_response['response']
                    
                    conversation_entry = {
                        'timestamp': datetime.now().isoformat(),
                        'user_message': user_message,
                        'bot_response': bot_message,
                        'sources': rag_response.get('sources', {}),
                        'context_used': rag_response.get('context_used', ''),
                        'method': 'rag_fallback',
                        'session_id': session_id,
                        'feedback': None
                    }
                else:
                    bot_message = "I'm currently unavailable. Please try again later."
                    conversation_entry = {
                        'timestamp': datetime.now().isoformat(),
                        'user_message': user_message,
                        'bot_response': bot_message,
                        'method': 'offline',
                        'session_id': session_id,
                        'feedback': None
                    }
        
        # Store conversation in session
        if 'conversation' not in session:
            session['conversation'] = []
        session['conversation'].append(conversation_entry)
        
        # Save to file
        save_conversation(session_id, conversation_entry)
        
        return jsonify({
            'response': bot_message,
            'sources': conversation_entry.get('sources', {}),
            'method': conversation_entry.get('method'),
            'timestamp': conversation_entry['timestamp'],
            'message_id': len(session['conversation']) - 1
        })
        
    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        error_message = f"Sorry, I encountered an error: {str(e)}"
        return jsonify({'error': error_message}), 500

@app.route('/feedback', methods=['POST'])
def feedback():
    """Handle detailed feedback for bot responses with RAG system integration"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data:
            return jsonify({'error': 'No data provided'}), 400
            
        message_id = data.get('message_id')
        if message_id is None:
            return jsonify({'error': 'Message ID is required'}), 400
            
        # Validate session and conversation
        if 'conversation' not in session:
            return jsonify({'error': 'No active conversation'}), 400
            
        if not (0 <= message_id < len(session['conversation'])):
            return jsonify({'error': 'Invalid message ID'}), 400
        
        # Prepare feedback data with defaults for missing fields
        feedback_data = {
            'quality': data.get('feedback', 'unknown'),      # 'helpful', 'not_helpful', or 'unknown'
            'rating': data.get('rating', 0),                 # 0-5 scale, 0 means not rated
            'comment': data.get('comment', ''),              # Empty string if no comment
            'improvements': data.get('improvements', []),    # Empty list if no improvements
            'timestamp': datetime.now().isoformat()
        }
        
        # Update conversation with feedback
        conversation = session['conversation'][message_id]
        conversation['feedback'] = feedback_data
        
        # Store feedback in RAG system for continuous improvement
        if USE_RAG_SYSTEM and rag_system:
            try:
                rag_system.store_feedback(
                    query=conversation.get('user_message', ''),
                    response=conversation.get('bot_response', ''),
                    user_feedback=feedback_data,
                    session_id=session.get('session_id', 'unknown')
                )
            except Exception as rag_error:
                logger.error(f"RAG feedback storage failed: {rag_error}")
        
        # Update saved conversation
        try:
            update_feedback(session['session_id'], message_id, feedback_data)
        except Exception as storage_error:
            logger.error(f"Feedback storage failed: {storage_error}")
        
        return jsonify({
            'success': True, 
            'message': 'Thank you for your feedback!',
            'feedback_data': feedback_data
        })
        
    except Exception as e:
        logger.error(f"Error in feedback endpoint: {e}")
        return jsonify({'error': f'Internal server error: {str(e)}'}), 500
        
    except Exception as e:
        print(f"Error in feedback endpoint: {e}")
        return jsonify({'error': 'Failed to save feedback'}), 500

@app.route('/clear', methods=['POST'])
def clear_chat():
    """Clear current chat session"""
    try:
        session['conversation'] = []
        session['session_id'] = str(uuid.uuid4())
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/export', methods=['GET'])
def export_conversation():
    """Export conversation history"""
    try:
        conversation = session.get('conversation', [])
        if not conversation:
            return jsonify({'error': 'No conversation to export'}), 400
        
        # Format for export
        export_data = {
            'session_id': session.get('session_id'),
            'exported_at': datetime.now().isoformat(),
            'conversation_count': len(conversation),
            'conversation': conversation
        }
        
        return jsonify(export_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/stats', methods=['GET'])
def get_stats():
    """Get feedback statistics from RAG system"""
    try:
        if USE_RAG_SYSTEM and rag_system:
            stats = rag_system.get_feedback_stats()
            return jsonify(stats)
        else:
            return jsonify({'message': 'RAG system not available'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/update_context', methods=['POST'])
def update_context():
    """Update user context for personalized responses"""
    try:
        data = request.get_json()
        
        if 'education_level' in data:
            session['education_level'] = data['education_level']
        if 'interests' in data:
            session['interests'] = data['interests']
        if 'experience' in data:
            session['experience'] = data['experience']
            
        return jsonify({'success': True, 'message': 'Context updated successfully'})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def save_conversation(session_id, conversation_entry):
    """Save conversation to file"""
    try:
        filename = os.path.join(DATA_DIR, f"{session_id}.json")
        
        # Load existing conversation
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
        else:
            data = {
                'session_id': session_id,
                'created_at': datetime.now().isoformat(),
                'conversation': []
            }
        
        # Add new entry
        data['conversation'].append(conversation_entry)
        data['updated_at'] = datetime.now().isoformat()
        
        # Save back to file
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            
    except Exception as e:
        print(f"Error saving conversation: {e}")

def update_feedback(session_id, message_id, feedback_data):
    """Update feedback in saved conversation"""
    try:
        filename = os.path.join(DATA_DIR, f"{session_id}.json")
        
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Update feedback
            if 0 <= message_id < len(data['conversation']):
                data['conversation'][message_id]['feedback'] = feedback_data
                data['updated_at'] = datetime.now().isoformat()
                
                # Save back to file
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
        
        # Also save to feedback log for analytics
        feedback_entry = {
            'timestamp': datetime.now().isoformat(),
            'session_id': session_id,
            'message_id': message_id,
            'feedback': feedback_data
        }
        
        feedback_filename = os.path.join(DATA_DIR, "feedback.jsonl")
        with open(feedback_filename, 'a', encoding='utf-8') as f:
            f.write(json.dumps(feedback_entry) + '\n')
            
    except Exception as e:
        logger.error(f"Error updating feedback: {e}")

@app.route('/export', methods=['GET'])
def export_conversation():
    """Export conversation data"""
    try:
        conversation = session.get('conversation', [])
        
        # Create export data
        export_data = {
            'session_id': session.get('session_id'),
            'export_timestamp': datetime.now().isoformat(),
            'conversation': conversation
        }
        
        return jsonify(export_data)
        
    except Exception as e:
        print(f"Error in export endpoint: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/clear_session', methods=['POST'])
def clear_session():
    """Clear current session"""
    session.clear()
    return jsonify({'success': True})

def format_bot_response(message):
    """Format bot response for better display"""
    # Replace bullet points with HTML
    message = message.replace('•', '<i class="fas fa-check-circle text-success"></i>')
    
    # Format recommendations section
    if '🎯' in message:
        message = message.replace('🎯', '<i class="fas fa-bullseye text-primary"></i>')
    
    if '💡' in message:
        message = message.replace('💡', '<i class="fas fa-lightbulb text-warning"></i>')
    
    # Format line breaks
    message = message.replace('\n', '<br>')
    
    return message

def save_conversation(conversation_entry):
    """Save conversation to file"""
    try:
        filename = f"{DATA_DIR}/conversations.jsonl"
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(json.dumps(conversation_entry) + '\n')
    except Exception as e:
        print(f"Error saving conversation: {e}")

def update_feedback(session_id, message_id, feedback):
    """Update feedback for a specific message"""
    try:
        # For simplicity, we'll append feedback updates to a separate file
        feedback_entry = {
            'timestamp': datetime.now().isoformat(),
            'session_id': session_id,
            'message_id': message_id,
            'feedback': feedback
        }
        
        filename = f"{DATA_DIR}/feedback.jsonl"
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(json.dumps(feedback_entry) + '\n')
    except Exception as e:
        print(f"Error updating feedback: {e}")

if __name__ == '__main__':
    print("🚀 Starting NextStep Career Guidance Bot with RAG System")
    print("="*60)
    print("🌐 Web Interface: http://localhost:5000")
    print("🤖 RAG System:", "✅ Enabled" if USE_RAG_SYSTEM else "❌ Disabled")
    print("📚 Knowledge Base: Loaded from comprehensive_knowledge_base.json")
    print("💬 Features: Real-time responses, Web search, Feedback learning")
    print("="*60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
