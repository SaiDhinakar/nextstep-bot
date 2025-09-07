# Create comprehensive salary and job market data
salary_job_market_data = {
    "entry_level_salaries": {
        "engineering": {
            "computer_science": {"range": "₹3-8 LPA", "top_companies": ["TCS", "Infosys", "Wipro", "Accenture"]},
            "mechanical": {"range": "₹2.5-6 LPA", "top_companies": ["Tata Motors", "Mahindra", "L&T", "BHEL"]},
            "civil": {"range": "₹2-5 LPA", "top_companies": ["L&T", "DLF", "Sobha", "Godrej Properties"]},
            "electrical": {"range": "₹2.5-6 LPA", "top_companies": ["Siemens", "ABB", "Schneider Electric", "BHEL"]}
        },
        "medical": {
            "mbbs_government": {"range": "₹4-8 LPA", "progression": "Increases significantly with specialization"},
            "mbbs_private": {"range": "₹2-5 LPA", "note": "Varies greatly by location and hospital"},
            "pharmacy": {"range": "₹2-4 LPA", "sectors": ["Pharmaceuticals", "Hospitals", "Government"]}
        },
        "commerce": {
            "ca_fresher": {"range": "₹6-12 LPA", "note": "One of the highest paying professional courses"},
            "bcom_graduate": {"range": "₹2-4 LPA", "roles": ["Accountant", "Banking", "Finance"]},
            "mba_finance": {"range": "₹6-15 LPA", "top_recruiters": ["Banks", "Consulting firms", "MNCs"]}
        },
        "arts": {
            "civil_services": {"range": "₹7-12 LPA", "note": "IAS/IPS officers, includes allowances"},
            "journalism": {"range": "₹3-6 LPA", "media_houses": ["Times Group", "NDTV", "Republic"]},
            "teaching": {"range": "₹3-8 LPA", "varies_by": ["Government vs Private", "School vs College"]}
        }
    },
    
    "growth_prospects": {
        "high_growth": ["Data Science", "AI/ML", "Cybersecurity", "Digital Marketing", "Cloud Computing"],
        "stable_growth": ["Civil Engineering", "Mechanical Engineering", "Teaching", "Healthcare"],
        "traditional_but_essential": ["Banking", "Accounting", "Government Services", "Legal Services"]
    },
    
    "government_job_opportunities": {
        "central_government": [
            {"exam": "UPSC", "posts": ["IAS", "IPS", "IFS"], "eligibility": "Graduation", "salary": "₹7-12 LPA"},
            {"exam": "SSC CGL", "posts": ["Assistant", "Inspector"], "eligibility": "Graduation", "salary": "₹4-7 LPA"},
            {"exam": "Banking (IBPS)", "posts": ["PO", "Clerk"], "eligibility": "Graduation", "salary": "₹3-8 LPA"}
        ],
        "state_government": [
            {"exam": "State PCS", "posts": ["State Civil Services"], "eligibility": "Graduation", "salary": "₹4-8 LPA"},
            {"exam": "Teacher Eligibility", "posts": ["Government Teacher"], "eligibility": "B.Ed", "salary": "₹3-6 LPA"}
        ]
    }
}

# Skills required for different career paths
skills_requirements = {
    "technical_skills": {
        "software_development": ["Programming Languages", "Database Management", "Web Technologies", "Problem Solving"],
        "data_science": ["Statistics", "Python/R", "Machine Learning", "Data Visualization"],
        "cybersecurity": ["Network Security", "Ethical Hacking", "Risk Assessment", "Incident Response"]
    },
    "soft_skills": {
        "management": ["Leadership", "Communication", "Team Management", "Strategic Thinking"],
        "sales_marketing": ["Communication", "Persuasion", "Market Analysis", "Customer Relations"],
        "healthcare": ["Empathy", "Attention to Detail", "Stress Management", "Communication"]
    },
    "domain_knowledge": {
        "finance": ["Financial Analysis", "Risk Management", "Taxation", "Investment Planning"],
        "law": ["Legal Research", "Case Study", "Constitutional Knowledge", "Argumentation"],
        "education": ["Subject Expertise", "Pedagogy", "Child Psychology", "Curriculum Development"]
    }
}

# Create comprehensive course duration and fees data
course_details = {
    "undergraduate_courses": {
        "engineering": {"duration": "4 years", "average_fees": "₹1-15 lakhs total", "government_vs_private": "Government: ₹1-3L, Private: ₹8-15L"},
        "medical": {"duration": "5.5 years (MBBS)", "average_fees": "₹5-50 lakhs total", "government_vs_private": "Government: ₹5-10L, Private: ₹50L+"},
        "bsc": {"duration": "3 years", "average_fees": "₹30K-3 lakhs total", "specializations": "Available in 50+ subjects"},
        "bcom": {"duration": "3 years", "average_fees": "₹20K-2 lakhs total", "note": "Most affordable professional course"},
        "ba": {"duration": "3 years", "average_fees": "₹15K-1.5 lakhs total", "widest_scope": "100+ specialization options"}
    },
    "postgraduate_courses": {
        "mtech": {"duration": "2 years", "average_fees": "₹2-10 lakhs total", "research_focus": "High"},
        "mba": {"duration": "2 years", "average_fees": "₹5-40 lakhs total", "roi": "Very High"},
        "msc": {"duration": "2 years", "average_fees": "₹1-5 lakhs total", "research_career": "Excellent"},
        "ma": {"duration": "2 years", "average_fees": "₹50K-3 lakhs total", "civil_services": "Best preparation"}
    }
}

print("Comprehensive salary and job market data created!")
print("Skills requirements data created!") 
print("Course details with fees and duration created!")