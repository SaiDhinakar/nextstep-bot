#!/usr/bin/env python3
"""
Extract and consolidate training data from all script files into a comprehensive dataset
"""

import pandas as pd
import json
import re

def extract_training_data():
    """Extract all Q&A data from script files and create comprehensive training dataset"""
    
    # Comprehensive Q&A dataset extracted from all script files
    comprehensive_qa_data = [
        # After 10th options
        {
            "intent": "after_10th_streams",
            "question": "What streams can I choose after 10th?",
            "answer": "After 10th, you can choose from: 1) Science Stream - PCM (Physics, Chemistry, Maths) for engineering, PCB (Physics, Chemistry, Biology) for medical, PCMB for both options. 2) Commerce Stream - for CA, CS, MBA, banking, finance careers. 3) Arts/Humanities - for civil services, law, journalism, teaching. 4) Vocational courses - Polytechnic, ITI, paramedical for immediate job opportunities.",
            "category": "stream_selection"
        },
        {
            "intent": "science_pcm_careers",
            "question": "What careers can I pursue with PCM?",
            "answer": "PCM (Physics, Chemistry, Mathematics) career options: 1) Engineering - B.Tech/B.E. in Computer Science, Mechanical, Civil, Electrical, Electronics branches, 2) Architecture - B.Arch for building design, 3) Defense - Navy, Air Force technical branches, 4) B.Sc. in Physics, Chemistry, Mathematics, Statistics, 5) Aviation - Pilot training, Aircraft Maintenance Engineering, 6) Merchant Navy, 7) Research in pure sciences.",
            "category": "science_careers"
        },
        {
            "intent": "science_pcb_careers",
            "question": "What careers can I pursue with PCB?",
            "answer": "PCB (Physics, Chemistry, Biology) career options: 1) Medical - MBBS (Doctor), BDS (Dentist), BAMS (Ayurveda), BHMS (Homeopathy), 2) Pharmacy - B.Pharmacy, D.Pharmacy, 3) Nursing - B.Sc. Nursing, ANM, GNM, 4) Allied Health - Physiotherapy, Occupational Therapy, Medical Lab Technology, 5) Biotechnology, Microbiology, Biochemistry, 6) Veterinary Science, 7) Agriculture, Forestry, 8) Life Sciences research.",
            "category": "medical_careers"
        },
        {
            "intent": "commerce_stream_benefits",
            "question": "Why should I choose Commerce stream?",
            "answer": "Commerce stream benefits: 1) Excellent job opportunities in banking, finance, insurance sectors, 2) Professional courses - CA (Chartered Accountant), CS (Company Secretary), CMA with high salaries, 3) Management studies - MBA, BBA for leadership roles, 4) Government jobs - Banking exams, SSC, customs, taxation departments, 5) Entrepreneurship opportunities, 6) Lower education costs compared to engineering/medical, 7) Good work-life balance in many careers.",
            "category": "commerce_careers"
        },
        {
            "intent": "arts_stream_scope",
            "question": "What is the scope of Arts stream?",
            "answer": "Arts stream scope: 1) Civil Services - IAS, IPS, IFS with prestige and power, 2) Law - LLB leading to lawyer, judge, legal advisor careers, 3) Journalism - Print, electronic, digital media careers, 4) Teaching - School, college professor with good job security, 5) Social Work - NGO, community development, 6) Psychology - Counseling, clinical practice, 7) Languages - Translation, interpretation, 8) Creative fields - Writing, content creation, 9) Research - Historical, sociological studies.",
            "category": "arts_careers"
        },
        
        # Engineering specific
        {
            "intent": "computer_science_engineering",
            "question": "What is Computer Science Engineering?",
            "answer": "Computer Science Engineering (CSE): 4-year B.Tech program focusing on software development, algorithms, data structures, programming languages. Career opportunities: Software Developer (₹3-12 LPA), Data Scientist (₹6-18 LPA), AI/ML Engineer (₹8-25 LPA), Cybersecurity Analyst (₹5-15 LPA), Product Manager (₹10-30 LPA). Top companies: Google, Microsoft, Amazon, TCS, Infosys. Required skills: Programming (Java, Python, C++), problem-solving, logical thinking, mathematics.",
            "category": "engineering_branches"
        },
        {
            "intent": "mechanical_engineering_scope",
            "question": "What is the scope of Mechanical Engineering?",
            "answer": "Mechanical Engineering scope: Design, manufacture, and maintenance of mechanical systems. Career paths: Design Engineer (₹3-8 LPA), Production Engineer (₹3-7 LPA), Automotive Engineer (₹4-10 LPA), HVAC Engineer (₹3-6 LPA), Research & Development (₹5-12 LPA). Industries: Automotive (Tata Motors, Mahindra), Manufacturing (L&T, BHEL), Aerospace (HAL, ISRO), Power generation. Skills needed: CAD software, thermodynamics, mechanics, problem-solving.",
            "category": "engineering_branches"
        },
        {
            "intent": "civil_engineering_careers",
            "question": "What careers are available in Civil Engineering?",
            "answer": "Civil Engineering careers: Structural Engineer (₹3-8 LPA) - building design, Construction Manager (₹4-10 LPA) - project management, Urban Planner (₹4-8 LPA) - city development, Transportation Engineer (₹3-7 LPA) - roads, railways, Water Resources Engineer (₹3-6 LPA) - dams, irrigation, Government jobs - PWD, railways, CPWD. Top companies: L&T, DLF, Godrej Properties, Sobha Developers. Skills: AutoCAD, project management, surveying, materials knowledge.",
            "category": "engineering_branches"
        },
        {
            "intent": "electrical_engineering_opportunities",
            "question": "What opportunities are there in Electrical Engineering?",
            "answer": "Electrical Engineering opportunities: Power Systems Engineer (₹3-8 LPA) - electricity generation/distribution, Electronics Engineer (₹3-7 LPA) - circuit design, Control Systems Engineer (₹4-9 LPA) - automation, Renewable Energy Engineer (₹4-8 LPA) - solar, wind power. Companies: Siemens, ABB, Schneider Electric, BHEL, NTPC. Government: State Electricity Boards, Power Grid Corporation. Skills: Circuit analysis, power systems, programming, electronics knowledge.",
            "category": "engineering_branches"
        },
        
        # Medical careers
        {
            "intent": "mbbs_career_path",
            "question": "What is the career path after MBBS?",
            "answer": "MBBS career path: 1) General Practice - Clinic/Hospital (₹4-10 LPA), 2) Specialization - MD/MS through NEET-PG (₹8-50 LPA depending on specialty), 3) Government Medical Officer (₹6-12 LPA), 4) Private Hospital employment (₹5-15 LPA), 5) Medical Research, 6) Teaching - Medical college professor, 7) Administrative roles in healthcare. Popular specializations: Cardiology, Neurology, Orthopedics, Pediatrics, Dermatology, Radiology.",
            "category": "medical_careers"
        },
        {
            "intent": "dental_career_options",
            "question": "What are the career options in dentistry?",
            "answer": "Dental career options after BDS: 1) Private Practice - Own dental clinic (₹5-20 LPA), 2) Hospital Dentist (₹3-8 LPA), 3) Specialization - MDS in Orthodontics, Oral Surgery, Periodontics (₹8-25 LPA), 4) Dental Products Companies, 5) Teaching in dental colleges, 6) Government dental services, 7) Dental Tourism sector. Skills needed: Manual dexterity, patience, attention to detail, communication skills. Investment: Clinic setup costs ₹5-15 lakhs.",
            "category": "medical_careers"
        },
        {
            "intent": "pharmacy_career_scope",
            "question": "What is the career scope in Pharmacy?",
            "answer": "Pharmacy career scope: 1) Hospital Pharmacist (₹3-6 LPA), 2) Community Pharmacy (₹2-5 LPA), 3) Pharmaceutical Industry - Drug development, quality control (₹3-8 LPA), 4) Medical Representative (₹3-7 LPA), 5) Drug Inspector (₹4-8 LPA government job), 6) Clinical Research (₹4-10 LPA), 7) Regulatory Affairs, 8) Own pharmacy business. Higher studies: M.Pharmacy, PhD for research careers. Companies: Sun Pharma, Dr. Reddy's, Cipla, Lupin.",
            "category": "medical_careers"
        },
        {
            "intent": "nursing_career_growth",
            "question": "What is the career growth in nursing?",
            "answer": "Nursing career growth: Entry level - Staff Nurse (₹2-4 LPA), Experienced - Senior Nurse (₹4-8 LPA), Administrative - Nursing Supervisor (₹6-12 LPA), Specialized - ICU, OT, Emergency (₹5-10 LPA). International opportunities: USA, UK, Canada, Australia (₹15-30 LPA). Higher education: M.Sc. Nursing, Nursing Administration. Specializations: Critical Care, Pediatric, Psychiatric, Community Health nursing. Job security: Very high, essential healthcare service.",
            "category": "medical_careers"
        },
        
        # Commerce careers
        {
            "intent": "ca_career_details",
            "question": "Tell me about CA (Chartered Accountancy) career",
            "answer": "CA (Chartered Accountant) career: India's premier financial qualification. Course duration: 3-4 years with Foundation, Intermediate, Final levels plus articleship. Career options: Public Practice (₹8-50 LPA), Corporate jobs - CFO, Finance Manager (₹10-30 LPA), Government - Income Tax, CAG (₹8-15 LPA), Consulting firms (₹12-40 LPA). Skills: Accounting, taxation, auditing, financial analysis. Success rate: 5-10% making it highly prestigious and well-paid.",
            "category": "commerce_careers"
        },
        {
            "intent": "cs_company_secretary",
            "question": "What is CS (Company Secretary) course?",
            "answer": "CS (Company Secretary) course: Professional course for corporate governance and compliance. Duration: 3 levels - Foundation, Executive, Professional. Career roles: Company Secretary (₹6-15 LPA), Compliance Officer (₹5-12 LPA), Corporate Legal roles (₹8-20 LPA), Independent practice (₹5-25 LPA). Top recruiters: Listed companies, MNCs, banks, government PSUs. Skills: Law knowledge, corporate governance, secretarial practice, communication. Advantage: Lower competition than CA.",
            "category": "commerce_careers"
        },
        {
            "intent": "bcom_career_options",
            "question": "What can I do after B.Com?",
            "answer": "B.Com career options: 1) Higher studies - MBA, M.Com, CA, CS, 2) Banking - Bank PO, Clerk through IBPS (₹3-8 LPA), 3) Government - SSC CGL, Income Tax Inspector (₹4-8 LPA), 4) Private - Accountant, Finance Executive (₹2-5 LPA), 5) Insurance sector (₹3-6 LPA), 6) Teaching after M.Com, 7) Own business/trading. Specializations: Accounting, Finance, Banking, International Business, E-commerce.",
            "category": "commerce_careers"
        },
        {
            "intent": "mba_specializations",
            "question": "What are the MBA specializations?",
            "answer": "MBA specializations: 1) Finance - Investment banking, corporate finance (₹8-25 LPA), 2) Marketing - Brand management, digital marketing (₹6-20 LPA), 3) HR - Talent management, organizational development (₹6-15 LPA), 4) Operations - Supply chain, project management (₹7-18 LPA), 5) Strategy - Business consulting (₹10-30 LPA), 6) International Business - Global markets, 7) Healthcare Management, 8) Rural Management, 9) Digital Marketing, 10) Business Analytics.",
            "category": "commerce_careers"
        },
        
        # Tamil Nadu specific
        {
            "intent": "tn_samacheer_kalvi",
            "question": "What is Samacheer Kalvi in Tamil Nadu?",
            "answer": "Samacheer Kalvi is Tamil Nadu's Uniform System of School Education implemented to provide quality education without discrimination. Features: 1) Same syllabus for all schools (government, matriculation, CBSE), 2) Uniform textbooks and curriculum, 3) Equal opportunities for all students regardless of economic background, 4) Integration of 45,000 state board schools, 11,000 matriculation schools, 25 oriental schools, and 50 Anglo-Indian schools, 5) Books available in Tamil and English medium.",
            "category": "tn_specific"
        },
        {
            "intent": "tn_hsc_vocational_groups",
            "question": "What vocational groups are available in Tamil Nadu HSC?",
            "answer": "Tamil Nadu HSC vocational groups (Group codes 701-800): 1) Agriculture & related fields, 2) Textile Technology, 3) Automobile Engineering, 4) Computer Hardware & Networking, 5) Nursing Course, 6) Hotel Management & Catering, 7) Fashion Designing, 8) Beauty & Wellness, 9) Food Processing Technology, 10) Electronics Engineering, 11) Mechanical Engineering trades, 12) Civil Engineering, 13) Fisheries, 14) Co-operative Management, 15) Photography, 16) Music combinations. These provide direct job opportunities after 12th.",
            "category": "tn_specific"
        },
        {
            "intent": "tn_engineering_admission",
            "question": "How does engineering admission work in Tamil Nadu?",
            "answer": "Tamil Nadu engineering admission through TNEA (Tamil Nadu Engineering Admissions): 1) Based on 12th marks (no separate entrance exam), 2) Cutoff marks calculated for each branch and college, 3) Counseling conducted by Anna University, 4) Seats available in government, aided, and self-financing colleges, 5) Reservation: 69% for various categories, 6) Special categories: Sports, Ex-servicemen, Differently-abled, 7) Online application and document verification process, 8) Multiple rounds of counseling for seat allotment.",
            "category": "tn_specific"
        },
        
        # Government jobs
        {
            "intent": "upsc_exam_details",
            "question": "Tell me about UPSC civil services exam",
            "answer": "UPSC Civil Services Examination: India's most prestigious exam for IAS, IPS, IFS officers. Process: 1) Preliminary exam (Objective) - General Studies + CSAT, 2) Main exam (Descriptive) - 9 papers including optional subject, 3) Personality test (Interview), 4) Total duration: 12-18 months. Eligibility: Graduation, age 21-32 years. Services: IAS (₹7-12 LPA), IPS (₹7-12 LPA), IFS (₹7-12 LPA), Group A services. Attempts: General - 6, OBC - 9, SC/ST - unlimited till age limit.",
            "category": "government_jobs"
        },
        {
            "intent": "ssc_cgl_exam",
            "question": "What is SSC CGL exam?",
            "answer": "SSC CGL (Staff Selection Commission Combined Graduate Level): Central government recruitment exam. Stages: 1) Tier-I (Computer Based) - General Intelligence, Quantitative Aptitude, English, General Awareness, 2) Tier-II (Computer Based) - Quantitative Abilities, English Language, Statistics (for specific posts), 3) Tier-III (Descriptive) - Essay/Letter writing, 4) Tier-IV (Skill test) - Data Entry/Computer Proficiency. Posts: Assistant, Inspector, Sub-Inspector, Examiner, Analyst. Salary: ₹4-7 LPA with government benefits.",
            "category": "government_jobs"
        },
        {
            "intent": "banking_exams_india",
            "question": "What are the banking exams in India?",
            "answer": "Banking exams in India: 1) IBPS PO (Probationary Officer) - ₹4-8 LPA, management trainee positions, 2) IBPS Clerk - ₹2.5-4 LPA, clerical positions, 3) SBI PO/Clerk - India's largest bank recruitment, 4) RBI Grade B - ₹8-15 LPA, central bank positions, 5) NABARD - rural development banking, 6) Regional Rural Banks (RRB), 7) IBPS SO (Specialist Officer) - IT, Law, Agriculture, Marketing. Exam pattern: Prelims + Mains + Interview. Eligibility: Graduation for PO, 12th pass for Clerk.",
            "category": "government_jobs"
        },
        {
            "intent": "teaching_government_jobs",
            "question": "What are the government teaching jobs?",
            "answer": "Government teaching jobs: 1) Primary Teacher (TET qualified) - ₹2.5-4 LPA, 2) Secondary Teacher (TGT) - B.Ed required, ₹3-5 LPA, 3) Senior Secondary Teacher (PGT) - Post-graduation + B.Ed, ₹4-6 LPA, 4) College Lecturer - NET/SET qualified, ₹4-8 LPA, 5) University Professor - PhD required, ₹6-15 LPA. Recruitment: State Education Departments, UGC, CSIR. Benefits: Job security, pension, medical facilities, holidays. Exams: State TET, CTET, NET, SET, SLET.",
            "category": "government_jobs"
        },
        
        # Modern careers
        {
            "intent": "data_science_career",
            "question": "What is Data Science as a career?",
            "answer": "Data Science career: High-demand field analyzing big data for business insights. Skills required: Statistics, Python/R programming, Machine Learning, SQL, Data Visualization. Career path: Data Analyst (₹3-6 LPA) → Data Scientist (₹6-15 LPA) → Senior Data Scientist (₹12-25 LPA) → Chief Data Officer (₹25+ LPA). Industries: IT, Banking, E-commerce, Healthcare, Manufacturing. Companies: Google, Amazon, Flipkart, Ola, Swiggy. Education: B.Tech CSE/IT, B.Sc. Statistics/Mathematics + Data Science certification.",
            "category": "modern_careers"
        },
        
        # Additional subject combinations
        {
            "intent": "class_11_subject_combinations",
            "question": "What subject combinations are available in 11th?",
            "answer": "Class 11 subject combinations: Science - 1) PCM + English + Optional (Computer Science/Physical Education), 2) PCB + English + Optional (Computer Science/Psychology), 3) PCMB + English (all four sciences). Commerce - Accountancy + Business Studies + Economics + English + Optional (Maths/Computer Science). Arts - History + Geography + Political Science + English + Optional (Economics/Sociology/Psychology/Philosophy).",
            "category": "subject_combinations"
        },
        {
            "intent": "optional_subjects_11th",
            "question": "What optional subjects can I choose in 11th?",
            "answer": "Optional subjects in 11th: Science stream - Computer Science, Physical Education, Psychology, Economics, Home Science. Commerce stream - Mathematics, Computer Science, Physical Education, Informatics Practices, Entrepreneurship. Arts stream - Economics, Sociology, Psychology, Philosophy, Home Science, Fine Arts, Music, Dance, Foreign languages (French, German, Spanish), Sanskrit, Regional languages.",
            "category": "subject_combinations"
        },
        {
            "intent": "pcmb_advantages",
            "question": "What are the advantages of taking PCMB?",
            "answer": "PCMB (Physics, Chemistry, Mathematics, Biology) advantages: 1) Keeps both engineering and medical options open, 2) Can appear for JEE Main/Advanced and NEET both, 3) Access to interdisciplinary fields like Biomedical Engineering, Biotechnology, Bioinformatics, 4) Agricultural Engineering opportunities, 5) Environmental Science careers, 6) Food Technology, 7) More flexibility in career decisions at class 12 level, 8) Strong foundation in all basic sciences.",
            "category": "subject_combinations"
        }
    ]
    
    return comprehensive_qa_data

def create_training_dataset():
    """Create comprehensive training dataset"""
    
    qa_data = extract_training_data()
    
    # Convert to DataFrame
    df = pd.DataFrame(qa_data)
    
    # Save as CSV
    df.to_csv('comprehensive_training_dataset.csv', index=False, encoding='utf-8')
    
    # Also create a JSON version for structured access
    with open('comprehensive_training_dataset.json', 'w', encoding='utf-8') as f:
        json.dump(qa_data, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Created comprehensive training dataset with {len(qa_data)} Q&A pairs")
    print(f"📊 Categories covered:")
    categories = df['category'].value_counts()
    for category, count in categories.items():
        print(f"   • {category}: {count} entries")
    
    return df

if __name__ == "__main__":
    df = create_training_dataset()
    print(f"\n📝 Dataset summary:")
    print(f"Total Q&A pairs: {len(df)}")
    print(f"Categories: {df['category'].nunique()}")
    print(f"Unique intents: {df['intent'].nunique()}")
