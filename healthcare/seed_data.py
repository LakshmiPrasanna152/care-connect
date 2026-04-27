

"""Seed database with initial data."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from werkzeug.security import generate_password_hash
from backend.utils.database import init_db, execute_db, query_db


def seed():
    print("Initializing database...")
    init_db()

    # Seed Admins (New Feature)
    print("Seeding admins...")
    from backend.services.auth_service import AuthService
    AuthService.create_admin('admin', 'admin123')
    AuthService.create_admin('sysadmin', 'secureStrong!23')

    # Check if doctors seeded
    existing = query_db('SELECT COUNT(*) as c FROM doctors', one=True)
    if existing and existing['c'] >= 60:
        print("Doctor data already seeded. Skipping doctors.")
        return

    print("Seeding doctors...")
    password_hash = generate_password_hash('doctor123', method='pbkdf2:sha256')

    doctors = [
        # ── Cardiology (5 doctors) ──────────────────────────────────────────────
        ('DOC-CARD001', 'Dr. Sarah Mitchell', 'sarah.mitchell@medsync.com', '+1-555-0101',
         password_hash, 'Cardiology', 15, 'City Heart Hospital',
         'Board-certified cardiologist specializing in interventional cardiology and heart failure management.', 1, 4.8),
        ('DOC-CARD002', 'Dr. Kevin Hart', 'kevin.hart@medsync.com', '+1-555-0113',
         password_hash, 'Cardiology', 10, 'Cardiac Care Institute',
         'Cardiologist focused on preventive cardiology, lipid management, and cardiac rehabilitation.', 1, 4.6),
        ('DOC-CARD003', 'Dr. Ananya Nair', 'ananya.nair@medsync.com', '+1-555-0114',
         password_hash, 'Cardiology', 8, 'HeartBeat Medical Center',
         'Specialist in electrophysiology, pacemaker implantation, and atrial fibrillation management.', 1, 4.7),
        ('DOC-CARD004', 'Dr. Samuel Torres', 'samuel.torres@medsync.com', '+1-555-0115',
         password_hash, 'Cardiology', 20, 'City Heart Hospital',
         'Senior cardiologist with extensive experience in echocardiography and valvular heart disease.', 1, 4.9),
        ('DOC-CARD005', 'Dr. Sophia Nguyen', 'sophia.nguyen@medsync.com', '+1-555-0116',
         password_hash, 'Cardiology', 6, 'CardioWell Clinic',
         'Cardiologist specializing in heart disease in women, congenital heart conditions, and hypertension.', 1, 4.5),

        # ── Neurology (5 doctors) ───────────────────────────────────────────────
        ('DOC-NEUR001', 'Dr. James Chen', 'james.chen@medsync.com', '+1-555-0102',
         password_hash, 'Neurology', 12, 'NeuroHealth Center',
         'Neurologist with expertise in headache disorders, epilepsy, and neurodegenerative diseases.', 1, 4.7),
        ('DOC-NEUR002', 'Dr. Fatima Al-Hassan', 'fatima.alhassan@medsync.com', '+1-555-0117',
         password_hash, 'Neurology', 9, 'Brain & Spine Institute',
         'Neurologist specializing in multiple sclerosis, neuro-immunology, and dementia care.', 1, 4.8),
        ('DOC-NEUR003', 'Dr. Carlos Mendoza', 'carlos.mendoza@medsync.com', '+1-555-0118',
         password_hash, 'Neurology', 14, 'NeuroHealth Center',
         'Expert in movement disorders including Parkinson\'s disease, tremors, and dystonia.', 1, 4.6),
        ('DOC-NEUR004', 'Dr. Rachel Stone', 'rachel.stone@medsync.com', '+1-555-0119',
         password_hash, 'Neurology', 7, 'NeuroCare Hospital',
         'Neurologist with focus on pediatric neurology, developmental delays, and childhood epilepsy.', 1, 4.5),
        ('DOC-NEUR005', 'Dr. Vikram Iyer', 'vikram.iyer@medsync.com', '+1-555-0120',
         password_hash, 'Neurology', 17, 'Brain & Spine Institute',
         'Stroke neurologist specializing in acute stroke intervention and neuro-rehabilitation.', 1, 4.9),

        # ── Dermatology (5 doctors) ─────────────────────────────────────────────
        ('DOC-DERM001', 'Dr. Priya Sharma', 'priya.sharma@medsync.com', '+1-555-0103',
         password_hash, 'Dermatology', 10, 'SkinCare Clinic',
         'Dermatologist specializing in medical and cosmetic dermatology, skin cancer screening.', 1, 4.9),
        ('DOC-DERM002', 'Dr. Ethan Brooks', 'ethan.brooks@medsync.com', '+1-555-0121',
         password_hash, 'Dermatology', 8, 'DermaCare Center',
         'Dermatologist focused on acne, rosacea, hair loss, and laser treatments.', 1, 4.7),
        ('DOC-DERM003', 'Dr. Mei-Ling Zhou', 'meiling.zhou@medsync.com', '+1-555-0122',
         password_hash, 'Dermatology', 13, 'GlowSkin Dermatology',
         'Expert in autoimmune skin diseases such as lupus, psoriasis, and pemphigus.', 1, 4.8),
        ('DOC-DERM004', 'Dr. Nathan Blake', 'nathan.blake@medsync.com', '+1-555-0123',
         password_hash, 'Dermatology', 5, 'SkinCare Clinic',
         'Dermatologist specializing in pediatric dermatology and eczema management.', 1, 4.5),
        ('DOC-DERM005', 'Dr. Aisha Okafor', 'aisha.okafor@medsync.com', '+1-555-0124',
         password_hash, 'Dermatology', 11, 'ClearSkin Institute',
         'Mohs surgeon and dermatologic oncologist specializing in skin cancer removal and reconstruction.', 1, 4.9),

        # ── Orthopedics (5 doctors) ─────────────────────────────────────────────
        ('DOC-ORTH001', 'Dr. Michael Brown', 'michael.brown@medsync.com', '+1-555-0104',
         password_hash, 'Orthopedics', 18, 'Joint & Spine Center',
         'Orthopedic surgeon specializing in sports medicine and joint replacement surgery.', 1, 4.6),
        ('DOC-ORTH002', 'Dr. Hiroshi Tanaka', 'hiroshi.tanaka@medsync.com', '+1-555-0125',
         password_hash, 'Orthopedics', 15, 'BoneHealth Clinic',
         'Spine surgeon specializing in disc herniation, scoliosis correction, and minimally invasive spine surgery.', 1, 4.8),
        ('DOC-ORTH003', 'Dr. Grace Kimani', 'grace.kimani@medsync.com', '+1-555-0126',
         password_hash, 'Orthopedics', 9, 'Active Life Orthopedics',
         'Orthopedic specialist in shoulder and knee reconstruction and arthroscopic surgery.', 1, 4.7),
        ('DOC-ORTH004', 'Dr. Lucas Ferrari', 'lucas.ferrari@medsync.com', '+1-555-0127',
         password_hash, 'Orthopedics', 12, 'Joint & Spine Center',
         'Expert in pediatric orthopedics, limb deformity correction, and bone tumor management.', 1, 4.5),
        ('DOC-ORTH005', 'Dr. Olivia Grant', 'olivia.grant@medsync.com', '+1-555-0128',
         password_hash, 'Orthopedics', 7, 'SportsMed Orthopedics',
         'Orthopedic physician focused on non-surgical management of orthopedic conditions and rehabilitation.', 1, 4.6),

        # ── Pediatrics (5 doctors) ──────────────────────────────────────────────
        ('DOC-PEDI001', 'Dr. Emily Davis', 'emily.davis@medsync.com', '+1-555-0105',
         password_hash, 'Pediatrics', 8, 'Children\'s Wellness Clinic',
         'Pediatrician focused on preventive care, developmental assessments, and childhood illnesses.', 1, 4.8),
        ('DOC-PEDI002', 'Dr. Omar Farouk', 'omar.farouk@medsync.com', '+1-555-0129',
         password_hash, 'Pediatrics', 11, 'KidCare Hospital',
         'Pediatric hospitalist specializing in complex childhood illnesses, allergies, and asthma.', 1, 4.7),
        ('DOC-PEDI003', 'Dr. Lena Hoffman', 'lena.hoffman@medsync.com', '+1-555-0130',
         password_hash, 'Pediatrics', 6, 'Children\'s Wellness Clinic',
         'Pediatrician with special interest in neonatal care and premature infant development.', 1, 4.6),
        ('DOC-PEDI004', 'Dr. Aaron Singh', 'aaron.singh@medsync.com', '+1-555-0131',
         password_hash, 'Pediatrics', 14, 'Bright Futures Pediatrics',
         'Pediatric neurologist specializing in attention disorders, autism spectrum, and learning disabilities.', 1, 4.9),
        ('DOC-PEDI005', 'Dr. Claire Dupont', 'claire.dupont@medsync.com', '+1-555-0132',
         password_hash, 'Pediatrics', 9, 'KidCare Hospital',
         'Adolescent medicine specialist addressing teen mental health, nutrition, and chronic disease management.', 1, 4.5),

        # ── Gastroenterology (5 doctors) ────────────────────────────────────────
        ('DOC-GAST001', 'Dr. Robert Wilson', 'robert.wilson@medsync.com', '+1-555-0106',
         password_hash, 'Gastroenterology', 14, 'Digestive Health Institute',
         'Gastroenterologist specializing in IBD, liver diseases, and advanced endoscopic procedures.', 1, 4.5),
        ('DOC-GAST002', 'Dr. Neha Verma', 'neha.verma@medsync.com', '+1-555-0133',
         password_hash, 'Gastroenterology', 10, 'GutCare Medical Center',
         'Gastroenterologist specializing in colorectal cancer screening and inflammatory bowel disease.', 1, 4.7),
        ('DOC-GAST003', 'Dr. Patrick O\'Brien', 'patrick.obrien@medsync.com', '+1-555-0134',
         password_hash, 'Gastroenterology', 17, 'Digestive Health Institute',
         'Hepatologist with expertise in viral hepatitis, alcoholic liver disease, and liver transplant evaluation.', 1, 4.8),
        ('DOC-GAST004', 'Dr. Yuki Matsumoto', 'yuki.matsumoto@medsync.com', '+1-555-0135',
         password_hash, 'Gastroenterology', 8, 'BellyWell Clinic',
         'Gastroenterologist focusing on functional GI disorders, IBS, and microbiome health.', 1, 4.6),
        ('DOC-GAST005', 'Dr. Isabella Russo', 'isabella.russo@medsync.com', '+1-555-0136',
         password_hash, 'Gastroenterology', 12, 'GutCare Medical Center',
         'Advanced endoscopist specializing in ERCP, EUS, and minimally invasive GI procedures.', 1, 4.9),

        # ── Pulmonology (5 doctors) ─────────────────────────────────────────────
        ('DOC-PULM001', 'Dr. Lisa Anderson', 'lisa.anderson@medsync.com', '+1-555-0107',
         password_hash, 'Pulmonology', 11, 'Breathing Care Center',
         'Pulmonologist with expertise in asthma, COPD, and interstitial lung diseases.', 1, 4.7),
        ('DOC-PULM002', 'Dr. Benjamin Osei', 'benjamin.osei@medsync.com', '+1-555-0137',
         password_hash, 'Pulmonology', 9, 'LungCare Institute',
         'Pulmonologist specializing in sleep apnea, pulmonary hypertension, and critical care medicine.', 1, 4.6),
        ('DOC-PULM003', 'Dr. Natasha Ivanova', 'natasha.ivanova@medsync.com', '+1-555-0138',
         password_hash, 'Pulmonology', 13, 'Breathing Care Center',
         'Interventional pulmonologist skilled in bronchoscopy, pleural disease management, and lung biopsy.', 1, 4.8),
        ('DOC-PULM004', 'Dr. Anthony Reyes', 'anthony.reyes@medsync.com', '+1-555-0139',
         password_hash, 'Pulmonology', 6, 'AirWay Health Center',
         'Pulmonologist with focus on occupational lung disease, environmental exposures, and lung cancer screening.', 1, 4.5),
        ('DOC-PULM005', 'Dr. Meera Krishnan', 'meera.krishnan@medsync.com', '+1-555-0140',
         password_hash, 'Pulmonology', 16, 'LungCare Institute',
         'Pulmonologist specializing in cystic fibrosis, bronchiectasis, and rare lung conditions.', 1, 4.9),

        # ── Endocrinology (5 doctors) ───────────────────────────────────────────
        ('DOC-ENDO001', 'Dr. Raj Patel', 'raj.patel@medsync.com', '+1-555-0108',
         password_hash, 'Endocrinology', 13, 'Diabetes & Hormone Center',
         'Endocrinologist specializing in diabetes management, thyroid disorders, and hormonal imbalances.', 1, 4.6),
        ('DOC-ENDO002', 'Dr. Sophie Laurent', 'sophie.laurent@medsync.com', '+1-555-0141',
         password_hash, 'Endocrinology', 8, 'HormoneHealth Clinic',
         'Endocrinologist specializing in PCOS, adrenal disorders, and reproductive endocrinology.', 1, 4.7),
        ('DOC-ENDO003', 'Dr. Kwame Asante', 'kwame.asante@medsync.com', '+1-555-0142',
         password_hash, 'Endocrinology', 15, 'Diabetes & Hormone Center',
         'Expert in thyroid cancer, parathyroid disorders, and neuroendocrine tumors.', 1, 4.8),
        ('DOC-ENDO004', 'Dr. Priya Kapoor', 'priya.kapoor@medsync.com', '+1-555-0143',
         password_hash, 'Endocrinology', 7, 'MetabolicCare Center',
         'Endocrinologist focused on obesity medicine, metabolic syndrome, and type 2 diabetes prevention.', 1, 4.5),
        ('DOC-ENDO005', 'Dr. Henry Nguyen', 'henry.nguyen@medsync.com', '+1-555-0144',
         password_hash, 'Endocrinology', 11, 'HormoneHealth Clinic',
         'Pediatric endocrinologist specializing in growth disorders, type 1 diabetes, and puberty concerns.', 1, 4.9),

        # ── Psychiatry (5 doctors) ──────────────────────────────────────────────
        ('DOC-PSYC001', 'Dr. Amanda Foster', 'amanda.foster@medsync.com', '+1-555-0109',
         password_hash, 'Psychiatry', 9, 'Mental Wellness Institute',
         'Psychiatrist specializing in anxiety, depression, PTSD, and cognitive behavioral therapy.', 1, 4.8),
        ('DOC-PSYC002', 'Dr. Emmanuel Okonkwo', 'emmanuel.okonkwo@medsync.com', '+1-555-0145',
         password_hash, 'Psychiatry', 12, 'MindCare Hospital',
         'Psychiatrist specializing in schizophrenia, bipolar disorder, and psychotic spectrum conditions.', 1, 4.6),
        ('DOC-PSYC003', 'Dr. Julia Schneider', 'julia.schneider@medsync.com', '+1-555-0146',
         password_hash, 'Psychiatry', 7, 'TherapyFirst Clinic',
         'Child and adolescent psychiatrist focused on ADHD, autism, behavioral disorders, and school anxiety.', 1, 4.7),
        ('DOC-PSYC004', 'Dr. Marcus Webb', 'marcus.webb@medsync.com', '+1-555-0147',
         password_hash, 'Psychiatry', 18, 'Mental Wellness Institute',
         'Addiction psychiatrist with expertise in substance use disorders and dual diagnosis treatment.', 1, 4.9),
        ('DOC-PSYC005', 'Dr. Amara Diallo', 'amara.diallo@medsync.com', '+1-555-0148',
         password_hash, 'Psychiatry', 5, 'MindCare Hospital',
         'Psychiatrist specializing in geriatric psychiatry, dementia-related behavioral issues, and late-life depression.', 1, 4.5),

        # ── Ophthalmology (5 doctors) ───────────────────────────────────────────
        ('DOC-OPTH001', 'Dr. David Kim', 'david.kim@medsync.com', '+1-555-0110',
         password_hash, 'Ophthalmology', 16, 'Vision Care Center',
         'Ophthalmologist specializing in cataract surgery, glaucoma treatment, and retinal disorders.', 1, 4.7),
        ('DOC-OPTH002', 'Dr. Elena Petrova', 'elena.petrova@medsync.com', '+1-555-0149',
         password_hash, 'Ophthalmology', 11, 'ClearVision Eye Clinic',
         'Cornea specialist with expertise in corneal transplants, refractive surgery, and dry eye disease.', 1, 4.8),
        ('DOC-OPTH003', 'Dr. Julian Morales', 'julian.morales@medsync.com', '+1-555-0150',
         password_hash, 'Ophthalmology', 8, 'Vision Care Center',
         'Retinal specialist focusing on diabetic retinopathy, macular degeneration, and retinal detachment.', 1, 4.6),
        ('DOC-OPTH004', 'Dr. Sunita Bose', 'sunita.bose@medsync.com', '+1-555-0151',
         password_hash, 'Ophthalmology', 13, 'EyeFirst Hospital',
         'Glaucoma specialist with experience in trabeculectomy, MIGS, and laser therapy for glaucoma.', 1, 4.9),
        ('DOC-OPTH005', 'Dr. Connor Walsh', 'connor.walsh@medsync.com', '+1-555-0152',
         password_hash, 'Ophthalmology', 6, 'ClearVision Eye Clinic',
         'Oculoplastic surgeon specializing in eyelid surgery, orbital tumors, and lacrimal system disorders.', 1, 4.5),

        # ── ENT (5 doctors) ─────────────────────────────────────────────────────
        ('DOC-ENT001', 'Dr. Maria Garcia', 'maria.garcia@medsync.com', '+1-555-0111',
         password_hash, 'ENT', 10, 'Ear Nose Throat Specialists',
         'ENT specialist with expertise in sinus disorders, hearing loss, and head & neck surgery.', 1, 4.5),
        ('DOC-ENT002', 'Dr. Ibrahim Suleiman', 'ibrahim.suleiman@medsync.com', '+1-555-0153',
         password_hash, 'ENT', 14, 'HeadNeck Surgery Center',
         'Head and neck oncologist specializing in thyroid surgery, salivary gland tumors, and laryngeal cancer.', 1, 4.8),
        ('DOC-ENT003', 'Dr. Chloe Martin', 'chloe.martin@medsync.com', '+1-555-0154',
         password_hash, 'ENT', 7, 'Ear Nose Throat Specialists',
         'ENT specialist focused on pediatric ear, nose, and throat conditions including tonsillectomy and tube placement.', 1, 4.7),
        ('DOC-ENT004', 'Dr. Arjun Mehta', 'arjun.mehta@medsync.com', '+1-555-0155',
         password_hash, 'ENT', 9, 'SoundClear Audiology & ENT',
         'Otologist specializing in cochlear implants, hearing restoration, and chronic ear disease.', 1, 4.6),
        ('DOC-ENT005', 'Dr. Bridget Flynn', 'bridget.flynn@medsync.com', '+1-555-0156',
         password_hash, 'ENT', 12, 'HeadNeck Surgery Center',
         'Rhinologist skilled in functional endoscopic sinus surgery, skull base surgery, and nasal reconstruction.', 1, 4.9),

        # ── General Medicine (5 doctors) ────────────────────────────────────────
        ('DOC-GENM001', 'Dr. Thomas Lee', 'thomas.lee@medsync.com', '+1-555-0112',
         password_hash, 'General Medicine', 20, 'HealthFirst Primary Care',
         'Experienced general practitioner providing comprehensive primary care and health screenings.', 1, 4.9),
        ('DOC-GENM002', 'Dr. Yemi Adeyemi', 'yemi.adeyemi@medsync.com', '+1-555-0157',
         password_hash, 'General Medicine', 11, 'CommunityHealth Clinic',
         'Family medicine doctor focusing on chronic disease management, preventive care, and lifestyle medicine.', 1, 4.7),
        ('DOC-GENM003', 'Dr. Ingrid Larsson', 'ingrid.larsson@medsync.com', '+1-555-0158',
         password_hash, 'General Medicine', 8, 'HealthFirst Primary Care',
         'General practitioner with special interest in travel medicine, vaccinations, and occupational health.', 1, 4.6),
        ('DOC-GENM004', 'Dr. Sean Murphy', 'sean.murphy@medsync.com', '+1-555-0159',
         password_hash, 'General Medicine', 16, 'FullCare Medical Group',
         'Internal medicine specialist experienced in managing complex multi-system diseases in adults.', 1, 4.8),
        ('DOC-GENM005', 'Dr. Divya Reddy', 'divya.reddy@medsync.com', '+1-555-0160',
         password_hash, 'General Medicine', 6, 'CommunityHealth Clinic',
         'General physician focused on women\'s health, geriatric care, and preventive medicine programs.', 1, 4.5),
    ]

    for doc in doctors:
        execute_db(
            '''INSERT INTO doctors (doctor_id, full_name, email, phone, password_hash,
               specialization, experience_years, hospital, bio, verified, rating)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
            doc
        )

    print(f"  Seeded {len(doctors)} doctors")

    # Seed disease-specialization mappings
    print("Seeding disease-specialization mappings...")
    mappings = [
        ('Heart Disease', 'Cardiology', 'Coronary artery disease, heart failure, arrhythmia'),
        ('Hypertension', 'Cardiology', 'High blood pressure management'),
        ('Chest Pain', 'Cardiology', 'Angina, cardiac evaluation'),
        ('Arrhythmia', 'Cardiology', 'Irregular heartbeat conditions'),
        ('Migraine', 'Neurology', 'Chronic headaches and migraines'),
        ('Epilepsy', 'Neurology', 'Seizure disorders'),
        ('Stroke', 'Neurology', 'Cerebrovascular accidents'),
        ('Neuropathy', 'Neurology', 'Nerve damage and pain'),
        ('Alzheimer\'s', 'Neurology', 'Neurodegenerative memory disorders'),
        ('Eczema', 'Dermatology', 'Atopic dermatitis and skin inflammation'),
        ('Psoriasis', 'Dermatology', 'Chronic autoimmune skin condition'),
        ('Acne', 'Dermatology', 'Skin acne and scarring'),
        ('Skin Cancer', 'Dermatology', 'Melanoma and other skin cancers'),
        ('Arthritis', 'Orthopedics', 'Joint inflammation and degeneration'),
        ('Back Pain', 'Orthopedics', 'Spinal conditions and disc problems'),
        ('Fracture', 'Orthopedics', 'Bone fractures and injuries'),
        ('Sports Injury', 'Orthopedics', 'Athletic injuries and rehabilitation'),
        ('Common Cold', 'Pediatrics', 'Upper respiratory infections in children'),
        ('Childhood Asthma', 'Pediatrics', 'Pediatric respiratory conditions'),
        ('Growth Disorders', 'Pediatrics', 'Developmental and growth issues'),
        ('GERD', 'Gastroenterology', 'Gastroesophageal reflux disease'),
        ('IBS', 'Gastroenterology', 'Irritable bowel syndrome'),
        ('Liver Disease', 'Gastroenterology', 'Hepatitis, cirrhosis, fatty liver'),
        ('Ulcer', 'Gastroenterology', 'Stomach and duodenal ulcers'),
        ('Asthma', 'Pulmonology', 'Chronic respiratory condition'),
        ('COPD', 'Pulmonology', 'Chronic obstructive pulmonary disease'),
        ('Pneumonia', 'Pulmonology', 'Lung infection'),
        ('Bronchitis', 'Pulmonology', 'Bronchial inflammation'),
        ('Diabetes', 'Endocrinology', 'Type 1 and Type 2 diabetes'),
        ('Thyroid Disorder', 'Endocrinology', 'Hypothyroidism and hyperthyroidism'),
        ('Hormonal Imbalance', 'Endocrinology', 'Endocrine system disorders'),
        ('PCOS', 'Endocrinology', 'Polycystic ovary syndrome'),
        ('Depression', 'Psychiatry', 'Clinical depression and mood disorders'),
        ('Anxiety', 'Psychiatry', 'Generalized anxiety and panic disorders'),
        ('PTSD', 'Psychiatry', 'Post-traumatic stress disorder'),
        ('Insomnia', 'Psychiatry', 'Chronic sleep disorders'),
        ('Cataracts', 'Ophthalmology', 'Lens clouding requiring surgery'),
        ('Glaucoma', 'Ophthalmology', 'Increased eye pressure'),
        ('Macular Degeneration', 'Ophthalmology', 'Age-related vision loss'),
        ('Sinusitis', 'ENT', 'Chronic sinus infections'),
        ('Tonsillitis', 'ENT', 'Tonsil inflammation'),
        ('Hearing Loss', 'ENT', 'Partial or complete hearing impairment'),
        ('Fever', 'General Medicine', 'General fever and infection'),
        ('Flu', 'General Medicine', 'Influenza virus infection'),
        ('Fatigue', 'General Medicine', 'Chronic tiredness and weakness'),
        ('Allergies', 'General Medicine', 'Allergic reactions and management'),
    ]

    for disease, spec, desc in mappings:
        execute_db(
            'INSERT INTO disease_specialization_mapping (disease, specialization, description) VALUES (?, ?, ?)',
            (disease, spec, desc)
        )

    print(f"  Seeded {len(mappings)} disease mappings")

    # Seed recurring weekly availability and generate the current month of slots.
    print("Seeding recurring weekly availability...")
    from datetime import datetime
    from backend.services.appointment_service import AppointmentService

    doctor_ids = query_db('SELECT id FROM doctors')
    slot_count = 0
    default_weekly_availability = [
        {'weekday': 0, 'start_time': '09:00', 'end_time': '12:00'},
        {'weekday': 0, 'start_time': '14:00', 'end_time': '17:00'},
        {'weekday': 1, 'start_time': '09:00', 'end_time': '12:00'},
        {'weekday': 1, 'start_time': '14:00', 'end_time': '17:00'},
        {'weekday': 2, 'start_time': '09:00', 'end_time': '12:00'},
        {'weekday': 2, 'start_time': '14:00', 'end_time': '17:00'},
        {'weekday': 3, 'start_time': '09:00', 'end_time': '12:00'},
        {'weekday': 3, 'start_time': '14:00', 'end_time': '17:00'},
        {'weekday': 4, 'start_time': '09:00', 'end_time': '12:00'},
        {'weekday': 4, 'start_time': '14:00', 'end_time': '17:00'},
        {'weekday': 5, 'start_time': '09:00', 'end_time': '12:00'},
        {'weekday': 5, 'start_time': '14:00', 'end_time': '17:00'},
        {'weekday': 6, 'start_time': '09:00', 'end_time': '12:00'},
        {'weekday': 6, 'start_time': '14:00', 'end_time': '17:00'},
    ]

    for doc in doctor_ids:
        rules, err = AppointmentService.save_weekly_availability(doc['id'], default_weekly_availability, 30)
        if err:
            raise RuntimeError(err)

        month_start, month_end = AppointmentService._month_bounds(datetime.now())
        month_slots = query_db(
            '''SELECT COUNT(*) as c FROM slots
               WHERE doctor_id = ? AND slot_date BETWEEN ? AND ?''',
            (doc['id'], month_start.strftime('%Y-%m-%d'), month_end.strftime('%Y-%m-%d')),
            one=True
        )
        slot_count += month_slots['c'] if month_slots else 0

    print(f"  Seeded {slot_count} availability slots")

    # Seed a test patient
    print("Seeding test patient...")
    test_password = generate_password_hash('patient123', method='pbkdf2:sha256')
    execute_db(
        '''INSERT INTO users (patient_id, full_name, email, phone, password_hash, role)
           VALUES (?, ?, ?, ?, ?, 'patient')''',
        ('PAT-TEST0001', 'John Doe', 'patient@medsync.com', '+1-555-0001', test_password)
    )

    print("\n✓ Database seeded successfully!")
    print("\nTest Accounts:")
    print("  Patient: patient@medsync.com / patient123")
    print("  Doctor:  sarah.mitchell@medsync.com / doctor123")
    print("  (All doctors use password: doctor123)")


if __name__ == '__main__':
    seed()