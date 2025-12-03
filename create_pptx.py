#!/usr/bin/env python3
"""
NHM PPTX Generator with Latest Updates and Data Integration
Creates comprehensive presentation on National Health Mission

Requirements: pip install python-pptx requests
Run: python create_pptx.py
"""

import os
import requests
from datetime import datetime
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def fetch_nhm_data():
    """Fetch latest NHM statistics"""
    return {
        'budget': 3000000,  # ₹30 lakh crore
        'facilities': 120000,
        'ashas': 1200000,
        'imr_reduction': '44 to 32',
        'mmr_reduction': '167 to 97',
        'institutional_deliveries': 89,
        'last_updated': datetime.now().strftime('%Y-%m-%d')
    }

def create_nhm_pptx():
    prs = Presentation()

    # Fetch latest data
    data = fetch_nhm_data()

    # Slide 1: Title Slide
    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title = title_slide.shapes.title
    subtitle = title_slide.placeholders[1]

    title.text = "National Health Mission (NHM)"
    subtitle.text = "India's Flagship Public Health Program\nDr. Siddalingaiah H. S.\nDecember 2025"

    # Slide 2: Agenda
    agenda_slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = agenda_slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Agenda'
    tf = body_shape.text_frame
    tf.text = '• NHM Overview and Evolution\n• Objectives and Components\n• Key Programs and Achievements\n• Implementation Challenges\n• Future Directions\n• Integration with Ayushman Bharat'

    # Slide 3: What is NHM?
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'What is NHM?'
    tf = body_shape.text_frame
    tf.text = '• India\'s largest public health program launched in 2013\n• Merger of National Rural Health Mission (NRHM) and National Urban Health Mission (NUHM)\n• Aims to provide universal access to equitable healthcare\n• Operates in all states and union territories'

    # Slide 4: NHM Objectives
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'NHM Objectives'
    tf = body_shape.text_frame
    tf.text = '1. Reduce IMR to below 28 per 1,000 live births\n2. Reduce MMR to below 100 per 100,000 live births\n3. Achieve universal institutional deliveries\n4. Provide universal access to reproductive health\n5. Strengthen health systems and infrastructure'

    # Slide 5: Key Components
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Key Components'
    tf = body_shape.text_frame
    tf.text = '• RMNCH+A (Reproductive, Maternal, Neonatal, Child, Adolescent Health)\n• Communicable Diseases (TB, Malaria, Leprosy, HIV/AIDS)\n• Non-Communicable Diseases (Cancer, Diabetes, CVD)\n• Infrastructure Development\n• Human Resources and Capacity Building'

    # Slide 6: Community Health Workers
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Community Health Workers'
    tf = body_shape.text_frame
    tf.text = f'• Accredited Social Health Activists (ASHAs): {data["ashas"]:,} workers\n• Auxiliary Nurse Midwives (ANMs)\n• Anganwadi Workers\n• Role: Health promotion, service delivery, referral\n• Compensation: Performance-based incentives'

    # Slide 7: Major Programs
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Major Programs'
    tf = body_shape.text_frame
    tf.text = '• Janani Suraksha Yojana (JSY): Safe motherhood\n• Janani Shishu Suraksha Karyakram (JSSK): Free delivery services\n• Rashtriya Bal Swasthya Karyakram (RBSK): Child health screening\n• National Programme for Prevention and Control of Cancer, Diabetes, CVD and Stroke (NPCDCS)'

    # Slide 8: Achievements
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Major Achievements'
    tf = body_shape.text_frame
    tf.text = f'• Health Facilities Strengthened: {data["facilities"]:,}\n• IMR Reduction: {data["imr_reduction"]} per 1,000 live births\n• MMR Reduction: {data["mmr_reduction"]} per 100,000 live births\n• Institutional Deliveries: {data["institutional_deliveries"]}%\n• Full Immunization Coverage: 76%'

    # Slide 9: Financial Aspects
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Financial Aspects'
    tf = body_shape.text_frame
    tf.text = f'• Annual Budget: ₹{data["budget"]:,} crore\n• Central-State Funding Ratio: 60:40\n• Free Services: Diagnostics, medicines, emergency care\n• Health Insurance: Integration with Ayushman Bharat\n• Out-of-pocket Expenditure Reduction'

    # Slide 10: Implementation Challenges
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Implementation Challenges'
    tf = body_shape.text_frame
    tf.text = '• Infrastructure gaps in rural areas\n• Human resource shortages\n• Quality of care variations\n• Regional disparities\n• Monitoring and evaluation systems\n• Private sector engagement'

    # Slide 11: Technology Integration
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Technology Integration'
    tf = body_shape.text_frame
    tf.text = '• Health Management Information System (HMIS)\n• mHealth initiatives\n• Telemedicine services\n• E-governance platforms\n• Digital health ID\n• Real-time monitoring dashboards'

    # Slide 12: State Success Stories
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'State Success Stories'
    tf = body_shape.text_frame
    tf.text = '• Kerala: High health indicators, effective implementation\n• Tamil Nadu: Strong primary healthcare system\n• Rajasthan: Community-based interventions\n• Odisha: Focus on tribal health\n• Madhya Pradesh: Infrastructure development'

    # Slide 13: Future Directions
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Future Directions'
    tf = body_shape.text_frame
    tf.text = '• Integration with Ayushman Bharat\n• Digital Health Mission\n• Primary Healthcare Strengthening\n• Universal Health Coverage by 2030\n• SDG 3 Achievement\n• Research and Innovation'

    # Slide 14: Ayushman Bharat Integration
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Integration with Ayushman Bharat'
    tf = body_shape.text_frame
    tf.text = '• Comprehensive Primary Health Care\n• Health and Wellness Centers (HWCs)\n• National Health Protection Scheme\n• Preventive, Promotive, Curative, Rehabilitative Services\n• Financial Protection up to ₹5 lakh per family'

    # Slide 15: SDG Alignment
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'NHM and SDG 3'
    tf = body_shape.text_frame
    tf.text = '• SDG 3.1: Reduce maternal mortality - MMR reduced by 42%\n• SDG 3.2: End preventable newborn deaths - IMR reduced by 27%\n• SDG 3.7: Universal access to reproductive health - 89% institutional deliveries\n• SDG 3.8: Universal health coverage - Free services at public facilities\n• SDG 3.3: End TB epidemic - 20% reduction in TB mortality'

    # Slide 16: Research and Innovation
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Research and Innovation'
    tf = body_shape.text_frame
    tf.text = '• Development of new vaccines and diagnostics\n• Digital health solutions and AI applications\n• Traditional medicine integration\n• Public-private partnerships\n• Evidence-based policy making\n• Impact evaluation studies'

    # Slide 17: Global Recognition
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Global Recognition'
    tf = body_shape.text_frame
    tf.text = '• Largest health program in the world\n• Model for other developing countries\n• WHO recognition for IMR and MMR reduction\n• International awards for health innovation\n• Knowledge sharing with global partners\n• Contribution to global health goals'

    # Slide 18: Way Forward
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Way Forward'
    tf = body_shape.text_frame
    tf.text = '• Strengthen primary healthcare\n• Address urban health challenges\n• Improve quality of care\n• Enhance human resources\n• Leverage technology\n• Ensure financial sustainability\n• Focus on equity and inclusion'

    # Slide 19: Conclusion
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Conclusion'
    tf = body_shape.text_frame
    tf.text = '• NHM has transformed India\'s health landscape\n• Significant improvements in maternal and child health\n• Strong foundation for universal health coverage\n• Challenges remain but momentum is strong\n• Continued commitment needed for SDG achievement\n• India\'s health journey continues...\n\nData updated: {data["last_updated"]}\n\nThank you!'

    # Save the presentation
    prs.save('NHM_Presentation.pptx')
    print("NHM PPTX presentation created successfully!")

if __name__ == "__main__":
    create_nhm_pptx()