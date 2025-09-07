# Let's organize all the comprehensive data about Indian education system into structured format for chatbot training

# First, let's create comprehensive data structure for the education system

indian_education_data = {
    "after_10th_options": {
        "traditional_streams": {
            "science": {
                "description": "Focuses on Mathematics, Physics, Chemistry, and Biology",
                "combinations": [
                    {
                        "name": "PCM (Physics, Chemistry, Mathematics)",
                        "subjects": ["Physics", "Chemistry", "Mathematics", "English", "Optional subject"],
                        "career_paths": ["Engineering (B.Tech/B.E.)", "Architecture", "Computer Science", "Aviation", "Navy/Air Force", "B.Sc."]
                    },
                    {
                        "name": "PCB (Physics, Chemistry, Biology)",
                        "subjects": ["Physics", "Chemistry", "Biology", "English", "Optional subject"],
                        "career_paths": ["Medical (MBBS/BDS)", "Nursing", "Pharmacy", "Biotechnology", "Physiotherapy", "Veterinary Science"]
                    },
                    {
                        "name": "PCMB (Physics, Chemistry, Mathematics, Biology)",
                        "subjects": ["Physics", "Chemistry", "Mathematics", "Biology", "English"],
                        "career_paths": ["Both medical and engineering options", "Biomedical Engineering", "Agricultural Science", "Environmental Science"]
                    }
                ]
            },
            "commerce": {
                "description": "Focuses on business, finance, and economic activities",
                "subjects": ["Accountancy", "Business Studies", "Economics", "Mathematics/Computer Science", "English"],
                "career_paths": ["CA (Chartered Accountant)", "CS (Company Secretary)", "MBA", "BBA", "B.Com", "Banking", "Finance", "Insurance"]
            },
            "arts_humanities": {
                "description": "Focuses on literature, social sciences, and cultural studies",
                "subjects": ["History", "Geography", "Political Science", "Sociology", "Psychology", "English", "Languages", "Economics"],
                "career_paths": ["BA", "Journalism", "Law", "Civil Services", "Social Work", "Teaching", "Mass Communication", "Foreign Languages"]
            }
        },
        "vocational_technical": {
            "polytechnic": {
                "duration": "3 years",
                "description": "Diploma in Engineering",
                "specializations": ["Computer Engineering", "Mechanical Engineering", "Civil Engineering", "Electrical Engineering", "Electronics & Communication"],
                "career_prospects": ["Junior Engineer", "Technician", "Technical Assistant", "Further studies (B.Tech lateral entry)"]
            },
            "iti_courses": {
                "duration": "1-2 years",
                "description": "Industrial Training Institute courses",
                "specializations": ["Electrician", "Fitter", "Welder", "Machinist", "Computer Operator", "Automobile Mechanic"],
                "career_prospects": ["Skilled technician", "Government jobs", "Private sector technical jobs", "Self-employment"]
            },
            "paramedical": {
                "duration": "1-3 years",
                "description": "Healthcare support courses",
                "specializations": ["Nursing", "Medical Lab Technology", "Radiology", "Physiotherapy", "Pharmacy Assistant"],
                "career_prospects": ["Hospital jobs", "Clinic work", "Government healthcare", "Further medical studies"]
            }
        }
    },
    
    "11th_12th_subjects": {
        "science_stream": {
            "mandatory": ["English", "Physics", "Chemistry"],
            "mathematics_group": ["Mathematics"],
            "biology_group": ["Biology"],
            "optional": ["Computer Science", "Physical Education", "Economics", "Psychology"]
        },
        "commerce_stream": {
            "mandatory": ["English", "Accountancy", "Business Studies", "Economics"],
            "optional": ["Mathematics", "Computer Science", "Physical Education", "Informatics Practices"]
        },
        "arts_stream": {
            "core_subjects": ["English", "History", "Geography", "Political Science"],
            "optional": ["Economics", "Sociology", "Psychology", "Philosophy", "Home Science", "Physical Education", "Languages"]
        }
    },
    
    "undergraduate_degrees": {
        "engineering": {
            "degree_types": ["B.Tech", "B.E."],
            "duration": "4 years",
            "eligibility": "12th PCM with 60-75% marks, JEE Main/Advanced",
            "major_branches": [
                {
                    "name": "Computer Science Engineering",
                    "career_paths": ["Software Developer", "Data Scientist", "Cybersecurity Analyst", "AI/ML Engineer"],
                    "interest_areas": ["Programming", "Problem-solving", "Technology", "Mathematics"]
                },
                {
                    "name": "Mechanical Engineering", 
                    "career_paths": ["Mechanical Engineer", "Design Engineer", "Production Engineer", "Automotive Engineer"],
                    "interest_areas": ["Machines", "Manufacturing", "Design", "Physics"]
                },
                {
                    "name": "Civil Engineering",
                    "career_paths": ["Civil Engineer", "Structural Engineer", "Construction Manager", "Urban Planner"],
                    "interest_areas": ["Construction", "Infrastructure", "Environmental planning", "Mathematics"]
                },
                {
                    "name": "Electrical Engineering",
                    "career_paths": ["Electrical Engineer", "Power Systems Engineer", "Electronics Engineer", "Automation Engineer"],
                    "interest_areas": ["Electronics", "Power systems", "Automation", "Physics"]
                },
                {
                    "name": "Electronics & Communication",
                    "career_paths": ["Electronics Engineer", "Telecom Engineer", "VLSI Designer", "Network Engineer"],
                    "interest_areas": ["Electronics", "Communication", "Signal processing", "Technology"]
                }
            ]
        },
        "medical": {
            "courses": [
                {
                    "name": "MBBS",
                    "duration": "5.5 years",
                    "eligibility": "12th PCB with 50% marks, NEET",
                    "career_paths": ["General Practitioner", "Specialist Doctor", "Medical Officer", "Medical Researcher"],
                    "interest_areas": ["Biology", "Helping people", "Medical science", "Human anatomy"]
                },
                {
                    "name": "BDS", 
                    "duration": "5 years",
                    "eligibility": "12th PCB with 50% marks, NEET",
                    "career_paths": ["Dentist", "Oral Surgeon", "Dental Specialist", "Dental Consultant"],
                    "interest_areas": ["Dental health", "Surgery", "Patient care", "Medical science"]
                },
                {
                    "name": "B.Pharmacy",
                    "duration": "4 years", 
                    "eligibility": "12th PCB/PCM with 50% marks",
                    "career_paths": ["Pharmacist", "Drug Inspector", "Pharmaceutical Researcher", "Medical Representative"],
                    "interest_areas": ["Chemistry", "Medicine", "Healthcare", "Research"]
                }
            ]
        },
        "science": {
            "courses": [
                {
                    "name": "B.Sc. Computer Science",
                    "duration": "3 years",
                    "eligibility": "12th Science with 50% marks",
                    "career_paths": ["Software Developer", "System Analyst", "Database Administrator", "IT Consultant"],
                    "interest_areas": ["Programming", "Technology", "Problem-solving", "Mathematics"]
                },
                {
                    "name": "B.Sc. Physics/Chemistry/Mathematics",
                    "duration": "3 years", 
                    "eligibility": "12th Science with relevant subjects",
                    "career_paths": ["Research Scientist", "Teacher", "Lab Technician", "Quality Analyst"],
                    "interest_areas": ["Scientific research", "Teaching", "Laboratory work", "Analysis"]
                },
                {
                    "name": "B.Sc. Biotechnology",
                    "duration": "3 years",
                    "eligibility": "12th PCB with 50% marks",
                    "career_paths": ["Biotechnology Researcher", "Quality Control Analyst", "Biotech Sales", "Lab Technician"],
                    "interest_areas": ["Biology", "Technology", "Research", "Innovation"]
                }
            ]
        },
        "commerce": {
            "courses": [
                {
                    "name": "B.Com",
                    "duration": "3 years",
                    "eligibility": "12th Commerce with 50% marks",
                    "career_paths": ["Accountant", "Tax Consultant", "Banking", "Financial Analyst"],
                    "interest_areas": ["Numbers", "Finance", "Business", "Economics"]
                },
                {
                    "name": "BBA",
                    "duration": "3 years",
                    "eligibility": "12th any stream with 50% marks",
                    "career_paths": ["Business Manager", "Marketing Executive", "HR Executive", "Operations Manager"],
                    "interest_areas": ["Management", "Leadership", "Business", "Communication"]
                },
                {
                    "name": "CA",
                    "duration": "3-4 years",
                    "eligibility": "12th Commerce, CA Foundation exam",
                    "career_paths": ["Chartered Accountant", "Tax Consultant", "Auditor", "Financial Advisor"],
                    "interest_areas": ["Accounting", "Finance", "Law", "Detail-oriented work"]
                }
            ]
        },
        "arts": {
            "courses": [
                {
                    "name": "BA",
                    "duration": "3 years",
                    "eligibility": "12th any stream with 50% marks",
                    "specializations": ["English", "History", "Political Science", "Economics", "Psychology", "Sociology"],
                    "career_paths": ["Civil Services", "Journalism", "Teaching", "Social Work", "Content Writing"],
                    "interest_areas": ["Literature", "Social issues", "History", "Politics", "Human behavior"]
                },
                {
                    "name": "LLB",
                    "duration": "3 years (after graduation) or 5 years (integrated)",
                    "eligibility": "Graduation for 3-year LLB, 12th for 5-year integrated",
                    "career_paths": ["Lawyer", "Legal Advisor", "Judge", "Legal Consultant"],
                    "interest_areas": ["Law", "Justice", "Debate", "Critical thinking"]
                }
            ]
        }
    },
    
    "postgraduate_degrees": {
        "engineering": [
            {
                "name": "M.Tech",
                "duration": "2 years", 
                "eligibility": "B.Tech/B.E. with 60% marks, GATE exam",
                "career_paths": ["R&D Engineer", "Senior Engineer", "Technical Consultant", "Academia"],
                "specializations": ["Computer Science", "VLSI", "Data Science", "Robotics", "AI/ML"]
            }
        ],
        "management": [
            {
                "name": "MBA",
                "duration": "2 years",
                "eligibility": "Graduation with 50% marks, CAT/XAT/MAT",
                "career_paths": ["Manager", "Consultant", "Business Analyst", "Entrepreneur"],
                "specializations": ["Finance", "Marketing", "HR", "Operations", "Strategy"]
            }
        ],
        "science": [
            {
                "name": "M.Sc.",
                "duration": "2 years",
                "eligibility": "B.Sc. with 50% marks",
                "career_paths": ["Research Scientist", "Professor", "Analyst", "Consultant"],
                "specializations": ["Physics", "Chemistry", "Mathematics", "Computer Science", "Biotechnology"]
            }
        ],
        "commerce": [
            {
                "name": "M.Com",
                "duration": "2 years",
                "eligibility": "B.Com with 50% marks", 
                "career_paths": ["Senior Accountant", "Financial Manager", "Tax Expert", "Banking Professional"]
            }
        ],
        "arts": [
            {
                "name": "MA",
                "duration": "2 years",
                "eligibility": "BA with 50% marks",
                "career_paths": ["Professor", "Researcher", "Writer", "Analyst", "Civil Servant"],
                "specializations": ["English", "History", "Political Science", "Economics", "Psychology"]
            }
        ],
        "computer_applications": [
            {
                "name": "MCA", 
                "duration": "2 years",
                "eligibility": "BCA/B.Sc. Computer Science with 50% marks",
                "career_paths": ["Software Developer", "System Analyst", "IT Manager", "Database Administrator"]
            }
        ],
        "education": [
            {
                "name": "M.Ed",
                "duration": "2 years",
                "eligibility": "B.Ed with 50% marks",
                "career_paths": ["Principal", "Education Administrator", "Curriculum Developer", "Educational Researcher"]
            }
        ]
    }
}

print("Data structure created successfully!")
print("Total categories:", len(indian_education_data))