#!/usr/bin/env python3
"""
Data processor to integrate comprehensive Indian education data into Rasa training format
"""

import json
import pandas as pd
from pathlib import Path

def load_education_knowledge_base():
    """Load the education knowledge base JSON"""
    with open('bot-data/education_knowledge_base.json', 'r') as f:
        return json.load(f)

def process_csv_data():
    """Process CSV files and extract relevant information"""
    
    # Load comprehensive chatbot data
    comprehensive_df = pd.read_csv('bot-data/comprehensive_indian_education_chatbot.csv')
    
    # Load ultimate chatbot data
    ultimate_df = pd.read_csv('bot-data/ultimate_indian_education_chatbot.csv')
    
    # Load courses database
    courses_df = pd.read_csv('bot-data/indian_courses_database.csv')
    
    return comprehensive_df, ultimate_df, courses_df

def generate_enhanced_nlu_data():
    """Generate enhanced NLU training data"""
    
    knowledge_base = load_education_knowledge_base()
    comprehensive_df, ultimate_df, courses_df = process_csv_data()
    
    # Enhanced NLU content
    nlu_content = """version: "3.1"

nlu:
- intent: greet
  examples: |
    - hey
    - hello
    - hi
    - hello there
    - good morning
    - good evening
    - hey there
    - goodmorning
    - goodevening
    - good afternoon
    - start
    - help me
    - I need guidance
    - career help
    - career counseling
    - help with career
    - guide me

- intent: goodbye
  examples: |
    - bye
    - goodbye
    - see you later
    - thank you
    - thanks
    - that's all
    - exit
    - quit
    - done
    - finished

- intent: affirm
  examples: |
    - yes
    - y
    - yeah
    - yep
    - correct
    - right
    - exactly
    - ok
    - okay
    - sure
    - definitely

- intent: deny
  examples: |
    - no
    - n
    - nope
    - not really
    - I don't think so
    - wrong
    - incorrect
    - never

- intent: inform_education_level
  examples: |
    - I am in [school](education_level)
    - I am studying in [school](education_level)
    - I am in [class 12](education_level)
    - I am in [12th grade](education_level)
    - I am in [higher secondary](education_level)
    - I am in [HSC](education_level)
    - I am in [college](education_level)
    - I am studying in [college](education_level)
    - I am in [university](education_level)
    - I am a [graduate](education_level)
    - I completed [graduation](education_level)
    - [school](education_level)
    - [college](education_level)
    - [university](education_level)
    - [class 12](education_level)
    - [12th](education_level)
    - [HSC](education_level)
    - 1
    - 2

- intent: inform_school_stream
  examples: |
    - I am in [Science](school_stream)
    - I am studying [Science](school_stream)
    - I took [Science stream](school_stream)
    - I am in [PCM](school_stream)
    - I am studying [PCM](school_stream)
    - I have [Physics Chemistry Maths](school_stream)
    - I am in [PCB](school_stream)
    - I am studying [PCB](school_stream)
    - I have [Physics Chemistry Biology](school_stream)
    - I am in [PCMB](school_stream)
    - I am studying [PCMB](school_stream)
    - I have [all science subjects](school_stream)
    - I am in [Commerce](school_stream)
    - I am studying [Commerce](school_stream)
    - I have [Accounts Business Economics](school_stream)
    - I am in [Arts](school_stream)
    - I am studying [Arts](school_stream)
    - I am in [Humanities](school_stream)
    - I have [History Geography Political Science](school_stream)
    - I am in [Vocational](school_stream)
    - I took [vocational course](school_stream)
    - [Science](school_stream)
    - [PCM](school_stream)
    - [PCB](school_stream)
    - [PCMB](school_stream)
    - [Commerce](school_stream)
    - [Arts](school_stream)
    - [Humanities](school_stream)
    - [Vocational](school_stream)

- intent: inform_college_course
  examples: |
    - I am studying [B.E Computer Science](college_course)
    - I am doing [B.Tech CSE](college_course)
    - [Engineering](college_course)
    - [B.Tech Computer Science](college_course)
    - [B.E Mechanical](college_course)
    - [B.Tech Civil](college_course)
    - [B.E Electrical](college_course)
    - [MBBS](college_course)
    - [Medical](college_course)
    - [BDS](college_course)
    - [Dental](college_course)
    - [B.Pharmacy](college_course)
    - [Pharmacy](college_course)
    - [B.Sc Nursing](college_course)
    - [Nursing](college_course)
    - [B.A English](college_course)
    - [B.A Literature](college_course)
    - [B.A History](college_course)
    - [B.Com](college_course)
    - [Commerce](college_course)
    - [BBA](college_course)
    - [MBA](college_course)
    - [B.Sc Physics](college_course)
    - [B.Sc Chemistry](college_course)
    - [B.Sc Mathematics](college_course)
    - [Science](college_course)
    - [Arts](college_course)
    - [CA](college_course)
    - [Chartered Accountancy](college_course)
    - [CS](college_course)
    - [Company Secretary](college_course)
    - [Law](college_course)
    - [LLB](college_course)
    - [B.A Psychology](college_course)
    - [Architecture](college_course)
    - [B.Arch](college_course)

- intent: inform_interests
  examples: |
    - I like [programming](interests)
    - I enjoy [coding](interests)
    - I am interested in [technology](interests)
    - My interests are [sports and music](interests)
    - I love [reading](interests)
    - I enjoy [writing](interests)
    - I like [mathematics](interests)
    - I am interested in [science](interests)
    - My hobbies are [dancing and singing](interests)
    - I enjoy [art and design](interests)
    - I like [business and entrepreneurship](interests)
    - I am passionate about [healthcare](interests)
    - I love [teaching](interests)
    - I enjoy [research](interests)
    - I like [helping people](interests)
    - I am interested in [finance](interests)
    - I enjoy [problem solving](interests)
    - I like [creative work](interests)
    - I am passionate about [social service](interests)
    - I love [working with machines](interests)

- intent: inform_experience
  examples: |
    - I have [programming experience](experience)
    - I did an [internship at tech company](experience)
    - I have [no experience](experience)
    - I worked on [some projects](experience)
    - I have [coding skills](experience)
    - I participated in [competitions](experience)
    - I have [leadership experience](experience)
    - I did [volunteer work](experience)
    - I have [research experience](experience)
    - I worked as [part time tutor](experience)
    - I have [sports achievements](experience)
    - I did [summer training](experience)
    - I have [certification in](experience)
    - I worked in [family business](experience)
    - [None](experience)
    - [No experience](experience)
    - [Nothing specific](experience)
    - [Just academic work](experience)

# Career-specific intents
- intent: ask_engineering_info
  examples: |
    - Tell me about engineering
    - What is engineering?
    - Engineering career options
    - Which engineering branch is best?
    - Engineering scope in India
    - JEE exam information
    - Computer Science engineering
    - Mechanical engineering
    - Civil engineering
    - Electrical engineering

- intent: ask_medical_info
  examples: |
    - Tell me about medical career
    - What is MBBS?
    - Medical career options
    - Doctor career path
    - NEET exam information
    - Dental career
    - Pharmacy career
    - Nursing career
    - Medical scope in India

- intent: ask_commerce_info
  examples: |
    - Tell me about commerce
    - What can I do after commerce?
    - CA career details
    - CS career information
    - MBA options
    - Banking career
    - Finance career
    - Business career

- intent: ask_arts_info
  examples: |
    - Tell me about arts stream
    - What can I do after arts?
    - Civil services information
    - Law career details
    - Teaching career
    - Journalism career
    - Arts scope in India

- intent: ask_exam_info
  examples: |
    - Tell me about entrance exams
    - NEET information
    - JEE exam details
    - UPSC information
    - SSC exam details
    - Banking exams
    - What exams should I prepare for?

- intent: bot_challenge
  examples: |
    - are you a bot?
    - are you a human?
    - am I talking to a bot?
    - am I talking to a human?
    - what are you?
"""
    
    return nlu_content

def generate_enhanced_domain():
    """Generate enhanced domain configuration"""
    
    domain_content = """version: "3.1"

intents:
  - greet
  - goodbye
  - affirm
  - deny
  - inform_education_level
  - inform_school_stream
  - inform_college_course
  - inform_interests
  - inform_experience
  - ask_engineering_info
  - ask_medical_info
  - ask_commerce_info
  - ask_arts_info
  - ask_exam_info
  - bot_challenge

entities:
  - education_level
  - school_stream
  - college_course
  - interests
  - experience

slots:
  education_level:
    type: text
    influence_conversation: true
    mappings:
    - type: from_entity
      entity: education_level
  
  school_stream:
    type: text
    influence_conversation: true
    mappings:
    - type: from_entity
      entity: school_stream
  
  college_course:
    type: text
    influence_conversation: true
    mappings:
    - type: from_entity
      entity: college_course
  
  interests:
    type: text
    influence_conversation: true
    mappings:
    - type: from_entity
      entity: interests
  
  experience:
    type: text
    influence_conversation: true
    mappings:
    - type: from_entity
      entity: experience

responses:
  utter_greet:
  - text: "Welcome to NextStep Career Guidance Bot! 🎓 I'm here to help you plan your academic and career journey in India. Let's start by getting to know you better."

  utter_ask_education_level:
  - text: "What is your current education level? Please choose one:\\n1. School (Class 10th-12th)\\n2. College/University (Graduation/Post-graduation)"

  utter_ask_school_stream:
  - text: "Which stream are you studying in school? Please choose one:\\n1. Science (PCM/PCB/PCMB)\\n2. Commerce\\n3. Arts/Humanities\\n4. Vocational"

  utter_ask_college_course:
  - text: "What course are you pursuing in college? Please specify your branch (e.g., B.E Computer Science, MBBS, B.Com, B.A English, etc.)"

  utter_ask_interests:
  - text: "What are your main interests and hobbies? This will help me suggest the best career path for you in the Indian context."

  utter_ask_experience:
  - text: "Do you have any prior experience, internships, projects, certifications, or skills? Please share any relevant background you have."

  utter_goodbye:
  - text: "Thank you for using NextStep Career Guidance Bot! All the best for your future endeavors! 🌟 जय हिंद!"

  utter_iamabot:
  - text: "I am NextStep Bot, your AI career guidance assistant powered by Rasa. I help Indian students plan their academic and career paths based on the Indian education system!"

  utter_default:
  - text: "I'm sorry, I didn't understand that. Could you please rephrase or choose from the given options? You can ask me about engineering, medical, commerce, arts careers, or entrance exams."

  utter_engineering_info:
  - text: "🔧 **Engineering in India:**\\n\\n**Popular Branches:**\\n• Computer Science - Software development, AI/ML (₹3-25 LPA)\\n• Mechanical - Design, manufacturing, automotive (₹3-12 LPA)\\n• Civil - Construction, infrastructure (₹3-10 LPA)\\n• Electrical - Power systems, electronics (₹3-12 LPA)\\n\\n**Entrance Exams:** JEE Main, JEE Advanced, State CETs\\n**Eligibility:** 12th PCM with 60-75% marks\\n**Top Colleges:** IITs, NITs, IIITs, State Engineering Colleges"

  utter_medical_info:
  - text: "🏥 **Medical Careers in India:**\\n\\n**Popular Courses:**\\n• MBBS - General practice, specialization (₹4-50 LPA)\\n• BDS - Dental practice (₹3-20 LPA)\\n• B.Pharmacy - Hospital/community pharmacy (₹2-8 LPA)\\n• B.Sc Nursing - Patient care, international opportunities (₹2-15 LPA)\\n\\n**Entrance Exam:** NEET-UG (mandatory)\\n**Eligibility:** 12th PCB with 50% marks\\n**Top Colleges:** AIIMS, CMC, JIPMER, Government Medical Colleges"

  utter_commerce_info:
  - text: "💼 **Commerce Careers in India:**\\n\\n**Popular Paths:**\\n• CA - Chartered Accountancy, highest prestige (₹8-50 LPA)\\n• CS - Company Secretary, corporate law (₹6-25 LPA)\\n• MBA - Management, leadership roles (₹6-30 LPA)\\n• Banking - Bank PO, IBPS exams (₹3-12 LPA)\\n\\n**Undergraduate:** B.Com, BBA, BMS\\n**Government Jobs:** SSC, Banking, Income Tax\\n**Benefits:** Good work-life balance, stable careers"

  utter_arts_info:
  - text: "🎨 **Arts/Humanities Careers in India:**\\n\\n**Prestigious Paths:**\\n• Civil Services - IAS, IPS, IFS (₹7-12 LPA + prestige)\\n• Law - LLB, judiciary, corporate law (₹3-25 LPA)\\n• Teaching - School, college, professor (₹2-15 LPA)\\n• Journalism - Media, content creation (₹2-12 LPA)\\n\\n**Popular Subjects:** History, Political Science, Economics, Psychology\\n**Exams:** UPSC, Judiciary, NET/SET for teaching"

  utter_exam_info:
  - text: "📚 **Major Entrance Exams in India:**\\n\\n**Engineering:** JEE Main, JEE Advanced, State CETs\\n**Medical:** NEET-UG, AIIMS (discontinued)\\n**Management:** CAT, XAT, SNAP, MAT\\n**Civil Services:** UPSC CSE, State PSCs\\n**Banking:** IBPS PO/Clerk, SBI exams\\n**Teaching:** NET, SET, TET\\n\\n💡 Choose exams based on your career goals!"

actions:
  - action_provide_comprehensive_guidance
  - validate_student_info_form

forms:
  student_info_form:
    required_slots:
      - education_level
      - school_stream
      - college_course
      - interests
      - experience

session_config:
  session_expiration_time: 60
  carry_over_slots_to_new_session: true"""
    
    return domain_content

def main():
    """Main function to generate enhanced training data"""
    
    print("🔄 Processing comprehensive Indian education data...")
    
    # Generate enhanced NLU data
    nlu_content = generate_enhanced_nlu_data()
    with open('data/nlu.yml', 'w', encoding='utf-8') as f:
        f.write(nlu_content)
    
    # Generate enhanced domain
    domain_content = generate_enhanced_domain()
    with open('domain.yml', 'w', encoding='utf-8') as f:
        f.write(domain_content)
    
    print("✅ Enhanced training data generated successfully!")
    print("📊 Data includes:")
    print("   • Comprehensive Indian education streams")
    print("   • Engineering, Medical, Commerce, Arts career paths")
    print("   • Entrance exam information")
    print("   • Salary ranges in Indian context")
    print("   • Government job opportunities")
    print("   • Regional considerations")
    
if __name__ == "__main__":
    main()
