# Now let's compile everything into a comprehensive dataset for the chatbot
# and export it as CSV files for easy training

import csv
import json

# Create a flattened dataset for chatbot training
chatbot_training_data = []

# Add Q&A pairs for after 10th options
chatbot_training_data.extend([
    {
        "intent": "after_10th_options",
        "question": "What can I do after 10th?",
        "answer": "After 10th, you have several options: 1) Choose Science stream (PCM/PCB/PCMB) for 11th-12th, 2) Choose Commerce stream for business and finance careers, 3) Choose Arts/Humanities stream for social sciences and liberal arts, 4) Pursue Polytechnic Diploma (3 years), 5) Join ITI courses (1-2 years), 6) Take up Paramedical courses, 7) Vocational training programs."
    },
    {
        "intent": "science_stream_after_10th",
        "question": "What subjects are there in Science stream after 10th?",
        "answer": "Science stream subjects after 10th: PCM (Physics, Chemistry, Mathematics) - for Engineering/Technology careers. PCB (Physics, Chemistry, Biology) - for Medical careers. PCMB (all four subjects) - for both options. Additional subjects: English (mandatory), Computer Science, Physical Education, Psychology as optional subjects."
    },
    {
        "intent": "commerce_stream_subjects", 
        "question": "What are the subjects in Commerce stream?",
        "answer": "Commerce stream subjects: Mandatory - Accountancy, Business Studies, Economics, English. Optional - Mathematics, Computer Science, Physical Education, Informatics Practices. This stream prepares you for careers in CA, CS, Banking, Finance, MBA, and business management."
    },
    {
        "intent": "arts_stream_subjects",
        "question": "What subjects are available in Arts stream?", 
        "answer": "Arts stream subjects: Core subjects - English, History, Geography, Political Science. Optional subjects - Economics, Sociology, Psychology, Philosophy, Home Science, Physical Education, Foreign Languages. This stream leads to careers in Civil Services, Law, Journalism, Teaching, Social Work, and Mass Communication."
    }
])

# Add engineering-related Q&A
chatbot_training_data.extend([
    {
        "intent": "engineering_branches",
        "question": "What are the main engineering branches?",
        "answer": "Major engineering branches: 1) Computer Science Engineering - Software development, AI/ML, Data Science, 2) Mechanical Engineering - Manufacturing, Automotive, Aerospace, 3) Civil Engineering - Construction, Infrastructure, Urban planning, 4) Electrical Engineering - Power systems, Electronics, Automation, 5) Electronics & Communication - Telecom, VLSI, Embedded systems, 6) Chemical Engineering - Process industries, Pharmaceuticals, 7) Biotechnology - Healthcare, Research, Biotech industries."
    },
    {
        "intent": "engineering_entrance_exams",
        "question": "What are the entrance exams for engineering?",
        "answer": "Engineering entrance exams: National level - JEE Main (for NITs, IIITs), JEE Advanced (for IITs). State level - TNEA (Tamil Nadu), COMEDK (Karnataka), TS EAMCET (Telangana), MH CET (Maharashtra). Eligibility: 12th PCM with 60-75% marks. JEE Main is conducted twice a year, JEE Advanced once a year."
    }
])

# Add medical-related Q&A
chatbot_training_data.extend([
    {
        "intent": "medical_courses",
        "question": "What are the medical courses available?",
        "answer": "Medical courses: 1) MBBS (5.5 years) - General medicine, 2) BDS (5 years) - Dental medicine, 3) BAMS (5.5 years) - Ayurvedic medicine, 4) BHMS (5.5 years) - Homeopathic medicine, 5) B.Pharmacy (4 years) - Pharmaceutical sciences, 6) Nursing (4 years), 7) Physiotherapy (4.5 years), 8) Veterinary (5.5 years). All require NEET-UG qualification."
    },
    {
        "intent": "neet_exam",
        "question": "Tell me about NEET exam",
        "answer": "NEET (National Eligibility cum Entrance Test): Mandatory for all medical courses including MBBS, BDS, AYUSH. Eligibility: 12th PCB with 50% marks (45% for reserved categories). Conducted once a year. Syllabus: Physics, Chemistry, Biology (11th & 12th). Total marks: 720. Duration: 3 hours. Language options: 13 languages including English, Hindi, Tamil."
    }
])

# Add Tamil Nadu specific Q&A
chatbot_training_data.extend([
    {
        "intent": "tn_education_system",
        "question": "How is Tamil Nadu education system different?",
        "answer": "Tamil Nadu education system features: 1) Samacheer Kalvi - Uniform education system across all schools, 2) Tamil Nadu State Board conducts SSLC (10th) and HSC (12th) exams, 3) Medium of instruction: Tamil and English, 4) 135 different group combinations in +1/+2, 5) Strong vocational education options, 6) Question papers available in multiple languages: Tamil, English, Telugu, Kannada, Malayalam, Urdu."
    },
    {
        "intent": "tn_hsc_groups",
        "question": "What are the group options in Tamil Nadu 12th?",
        "answer": "Tamil Nadu HSC groups: Academic streams - Science groups (101-110): PCM, PCB, PCMB combinations. Commerce groups (201-210): Economics, Commerce, Accountancy combinations. Arts groups (301-410): History, Political Science, Economics, Geography combinations. Vocational streams (701-800): Agriculture, Textile Technology, Automobile Engineering, Computer Hardware, Nursing, Hotel Management, Fashion Designing, Electronics, Mechanical, Civil Engineering."
    }
])

# Add postgraduate and career guidance Q&A
chatbot_training_data.extend([
    {
        "intent": "mba_details",
        "question": "What is MBA and its career prospects?",
        "answer": "MBA (Master of Business Administration): 2-year postgraduate program. Eligibility: Graduation with 50% marks. Entrance exams: CAT, XAT, MAT, GMAT. Specializations: Finance, Marketing, HR, Operations, Strategy, International Business. Career prospects: Manager (₹8-15 LPA), Consultant (₹10-20 LPA), Business Analyst (₹6-12 LPA). Top institutes: IIMs, ISB, XLRI, FMS."
    },
    {
        "intent": "government_jobs",
        "question": "What are the government job options?",
        "answer": "Government job opportunities: Central - UPSC (IAS/IPS ₹7-12 LPA), SSC CGL (₹4-7 LPA), Banking IBPS (₹3-8 LPA). State level - State PCS (₹4-8 LPA), Teaching (₹3-6 LPA), Police services. Defense - Army, Navy, Air Force officer positions. PSU jobs through GATE exam. Railways, Post Office, and various departmental exams. Eligibility varies from 12th to graduation level."
    },
    {
        "intent": "career_interest_guidance",
        "question": "How to choose career based on interests?",
        "answer": "Career selection based on interests: 1) Analytical/Logical thinkers - Engineering, Data Science, Research, 2) Biology/Medical interest - Doctor, Pharmacy, Biotechnology, 3) Creative/Artistic - Design, Architecture, Media, Journalism, 4) Business/Management - Commerce, MBA, CA, Banking, 5) Social service - Civil Services, Teaching, Social Work, Law, 6) Technical/Practical - Polytechnic, ITI, Skilled trades. Take aptitude tests and consider your natural strengths."
    }
])

# Save as CSV for chatbot training
with open('indian_education_chatbot_data.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=['intent', 'question', 'answer'])
    writer.writeheader()
    writer.writerows(chatbot_training_data)

# Create comprehensive course database
course_database = []

# Add all courses with complete details
for stream, details in indian_education_data['undergraduate_degrees'].items():
    if stream == 'engineering':
        for branch in details['major_branches']:
            course_database.append({
                'course_type': 'Undergraduate',
                'stream': 'Engineering', 
                'course_name': f"B.Tech {branch['name']}",
                'duration': '4 years',
                'eligibility': '12th PCM with 60-75% marks, JEE Main/Advanced',
                'career_paths': ', '.join(branch['career_paths']),
                'interest_areas': ', '.join(branch['interest_areas']),
                'average_salary': '₹3-8 LPA (entry level)',
                'entrance_exams': 'JEE Main, JEE Advanced, State CETs'
            })
    
    elif stream == 'medical':
        for course in details['courses']:
            course_database.append({
                'course_type': 'Undergraduate',
                'stream': 'Medical',
                'course_name': course['name'],
                'duration': course['duration'],
                'eligibility': course['eligibility'],
                'career_paths': ', '.join(course['career_paths']),
                'interest_areas': ', '.join(course['interest_areas']),
                'average_salary': '₹4-8 LPA (MBBS), varies by specialization',
                'entrance_exams': 'NEET-UG (mandatory)'
            })

# Save course database
with open('indian_courses_database.csv', 'w', newline='', encoding='utf-8') as file:
    fieldnames = ['course_type', 'stream', 'course_name', 'duration', 'eligibility', 'career_paths', 'interest_areas', 'average_salary', 'entrance_exams']
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(course_database)

print(f"Created chatbot training dataset with {len(chatbot_training_data)} Q&A pairs")
print(f"Created comprehensive course database with {len(course_database)} entries")
print("Files saved as:")
print("1. indian_education_chatbot_data.csv")  
print("2. indian_courses_database.csv")