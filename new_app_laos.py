# import streamlit as st
# import pandas as pd
# import plotly.express as px
# import plotly.graph_objects as go
# from datetime import datetime, timedelta
# import io
# import base64
# from pathlib import Path

# # Page configuration
# st.set_page_config(
#     page_title="DRI Foresight Framework",
#     page_icon="🔮",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Custom CSS for better styling
# st.markdown("""
# <style>
#     .main-header {
#         background: linear-gradient(90deg, #1a237e 0%, #3f51b5 100%);
#         color: white;
#         padding: 2rem;
#         border-radius: 10px;
#         margin-bottom: 2rem;
#         text-align: center;
#     }
    
#     .phase-card {
#         background: white;
#         border: 1px solid #e0e0e0;
#         border-radius: 8px;
#         padding: 1.5rem;
#         margin: 1rem 0;
#         box-shadow: 0 2px 4px rgba(0,0,0,0.1);
#     }
    
#     .ai-card {
#         background: #f5f7fa;
#         border: 1px solid #e0e0e0;
#         border-left: 4px solid #673ab7;
#         border-radius: 8px;
#         padding: 1.5rem;
#         margin: 1rem 0;
#     }
    
#     .signal-card {
#         background: #f8f9fa;
#         border-left: 4px solid #1976d2;
#         padding: 1rem;
#         margin: 0.5rem 0;
#         border-radius: 4px;
#     }
    
#     .signal-card.weak {
#         border-left-color: #ff9800;
#     }
    
#     .signal-card.strong {
#         border-left-color: #4caf50;
#     }
    
#     .policy-card {
#         background: #f8f9fa;
#         border: 1px solid #e0e0e0;
#         border-radius: 8px;
#         padding: 1.5rem;
#         margin: 1rem 0;
#     }
    
#     .priority-high {
#         background: #ffebee;
#         color: #c62828;
#         padding: 0.25rem 0.75rem;
#         border-radius: 20px;
#         font-size: 0.875rem;
#         font-weight: 500;
#     }
    
#     .priority-medium {
#         background: #fff3e0;
#         color: #e65100;
#         padding: 0.25rem 0.75rem;
#         border-radius: 20px;
#         font-size: 0.875rem;
#         font-weight: 500;
#     }
    
#     .priority-low {
#         background: #e8f5e9;
#         color: #2e7d32;
#         padding: 0.25rem 0.75rem;
#         border-radius: 20px;
#         font-size: 0.875rem;
#         font-weight: 500;
#     }
    
#     .completed-phase {
#         color: #4caf50;
#         font-weight: bold;
#     }
    
#     .current-phase {
#         color: #1976d2;
#         font-weight: bold;
#         background: #e3f2fd;
#         padding: 0.5rem;
#         border-radius: 4px;
#     }
    
#     .metric-card {
#         background: white;
#         border-radius: 8px;
#         padding: 1rem;
#         text-align: center;
#         box-shadow: 0 2px 4px rgba(0,0,0,0.1);
#     }
# </style>
# """, unsafe_allow_html=True)

# # Initialize session state
# def init_session_state():
#     if 'current_phase' not in st.session_state:
#         st.session_state.current_phase = 1
#     if 'completed_phases' not in st.session_state:
#         st.session_state.completed_phases = []
#     if 'project_data' not in st.session_state:
#         st.session_state.project_data = {}
#     if 'uploaded_files' not in st.session_state:
#         st.session_state.uploaded_files = {
#             'domain_map': None,
#             'interviews': [],
#             'signals': [],
#             'data': []
#         }
#     if 'generated_content' not in st.session_state:
#         st.session_state.generated_content = {}

# init_session_state()

# def main():
#     # Header
#     st.markdown("""
#     <div class="main-header">
#         <h1>🔮 DRI Foresight Framework</h1>
#         <p>Strategic Foresight for Policy Development</p>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Sidebar navigation
#     with st.sidebar:
#         st.header("📋 Project Progress")
        
#         # Progress bar
#         total_phases = 6
#         progress = len(st.session_state.completed_phases) / total_phases
#         st.progress(progress)
#         st.write(f"{len(st.session_state.completed_phases)}/{total_phases} phases completed ({progress*100:.0f}%)")
        
#         st.header("🗺️ Navigation")
        
#         phases = [
#             ("1️⃣ Framing", 1),
#             ("2️⃣ Horizon Scanning", 2),
#             ("3️⃣ Futuring", 3),
#             ("4️⃣ Visioning", 4),
#             ("5️⃣ Designing", 5),
#             ("6️⃣ Adapting", 6)
#         ]
        
#         for phase_name, phase_num in phases:
#             if phase_num in st.session_state.completed_phases:
#                 st.markdown(f"✅ **{phase_name}**")
#             elif phase_num == st.session_state.current_phase:
#                 st.markdown(f"▶️ **{phase_name}** (Current)")
#             else:
#                 st.write(f"⏳ {phase_name}")
        
#         st.header("🔧 Actions")
#         if st.button("📥 Export Project"):
#             export_project()
        
#         if st.button("🗑️ Reset Project"):
#             if st.checkbox("Confirm reset"):
#                 reset_project()
    
#     # Main content based on current phase
#     if st.session_state.current_phase == 1:
#         phase_1_framing()
#     elif st.session_state.current_phase == 2:
#         phase_2_scanning()
#     elif st.session_state.current_phase == 3:
#         phase_3_futuring()
#     elif st.session_state.current_phase == 4:
#         phase_4_visioning()
#     elif st.session_state.current_phase == 5:
#         phase_5_designing()
#     elif st.session_state.current_phase == 6:
#         phase_6_adapting()

# def phase_1_framing():
#     st.header("Phase 1: Framing 🎯")
#     st.write("Define the project scope, domain, and establish baseline understanding")
    
#     col1, col2 = st.columns([2, 1])
    
#     with col1:
#         # Project Setup
#         st.subheader("📝 Project Setup")
        
#         project_name = st.text_input("1. Project Name", 
#                                    value=st.session_state.project_data.get('name', ''),
#                                    placeholder="Enter project name")
#         if project_name:
#             st.session_state.project_data['name'] = project_name
        
#         # Domain Selection
#         st.write("2. Domain Focus")
#         domain_options = [
#             "Choose from past projects or create new...",
#             "Food Security & Self-Sufficiency in Lao PDR",
#             "Human Capital & TVET Development", 
#             "SMEs & Fiscal Policy Reform",
#             "Renewable Energy Transition",
#             "Digital Economy Transformation",
#             "Create New Domain"
#         ]
        
#         selected_domain = st.selectbox("Select Domain", domain_options)
        
#         if selected_domain == "Create New Domain":
#             new_domain = st.text_input("Enter new domain focus")
#             if new_domain:
#                 st.session_state.project_data['domain'] = new_domain
#         elif selected_domain != domain_options[0]:
#             st.session_state.project_data['domain'] = selected_domain
        
#         # Upload Draft Domain Map
#         st.subheader("🗺️ Upload Draft Domain Map")
#         domain_map_file = st.file_uploader(
#             "Upload existing domain map",
#             type=['pdf', 'doc', 'docx', 'ppt', 'pptx', 'jpg', 'jpeg', 'png'],
#             key="domain_map"
#         )
        
#         if domain_map_file:
#             st.session_state.uploaded_files['domain_map'] = domain_map_file
#             st.success(f"✅ Uploaded: {domain_map_file.name}")
        
#         # AI Domain Map Generation
#         st.markdown("""
#         <div class="ai-card">
#             <h4>🤖 AI-Enhanced Domain Map</h4>
#             <p>Generate or refine domain map based on uploaded draft and selected focus</p>
#         </div>
#         """, unsafe_allow_html=True)
        
#         col_gen, col_refine = st.columns(2)
#         with col_gen:
#             if st.button("🤖 Generate Domain Map"):
#                 generate_domain_map()
        
#         with col_refine:
#             if st.session_state.uploaded_files['domain_map']:
#                 if st.button("🔧 Refine Existing Map"):
#                     refine_domain_map()
        
#         # Display generated domain map
#         if 'domain_map' in st.session_state.generated_content:
#             st.subheader("Generated Domain Map")
#             domain_map_content = st.session_state.generated_content['domain_map']
            
#             edited_content = st.text_area(
#                 "Domain Map (editable):",
#                 value=domain_map_content,
#                 height=300,
#                 key="domain_map_edit"
#             )
#             st.session_state.generated_content['domain_map'] = edited_content
        
#         # Interview Data Upload
#         st.subheader("🎤 Interview Data")
#         interview_files = st.file_uploader(
#             "Upload interview transcripts or summaries",
#             type=['pdf', 'doc', 'docx', 'xlsx', 'xls', 'txt', 'mp3', 'wav', 'm4a'],
#             accept_multiple_files=True,
#             key="interviews"
#         )
        
#         if interview_files:
#             st.session_state.uploaded_files['interviews'] = interview_files
#             st.write(f"📁 {len(interview_files)} files uploaded")
#             for file in interview_files:
#                 st.write(f"• {file.name}")
            
#             if st.button("📊 Analyze Interview Data"):
#                 analyze_interviews()
        
#         # Display interview analysis
#         if 'interview_analysis' in st.session_state.generated_content:
#             st.subheader("Interview Analysis Results")
#             col_challenges, col_opportunities, col_visions = st.columns(3)
            
#             with col_challenges:
#                 st.markdown("""
#                 <div class="signal-card">
#                     <h4>🎯 Top Challenges</h4>
#                     <ul>
#                         <li>Limited technology access</li>
#                         <li>Climate change impacts</li>
#                         <li>Market connectivity</li>
#                     </ul>
#                 </div>
#                 """, unsafe_allow_html=True)
            
#             with col_opportunities:
#                 st.markdown("""
#                 <div class="signal-card">
#                     <h4>💡 Key Opportunities</h4>
#                     <ul>
#                         <li>ASEAN integration</li>
#                         <li>Youth engagement</li>
#                         <li>Digital transformation</li>
#                     </ul>
#                 </div>
#                 """, unsafe_allow_html=True)
            
#             with col_visions:
#                 st.markdown("""
#                 <div class="signal-card">
#                     <h4>🔮 Future Visions</h4>
#                     <ul>
#                         <li>Food self-sufficiency</li>
#                         <li>Export leadership</li>
#                         <li>Sustainable practices</li>
#                     </ul>
#                 </div>
#                 """, unsafe_allow_html=True)
    
#     with col2:
#         # Quick stats
#         st.subheader("📊 Quick Stats")
        
#         if st.session_state.project_data.get('name'):
#             st.metric("Project", "✅ Named")
#         else:
#             st.metric("Project", "❌ Unnamed")
        
#         if st.session_state.project_data.get('domain'):
#             st.metric("Domain", "✅ Selected")
#         else:
#             st.metric("Domain", "❌ Not Set")
        
#         if st.session_state.uploaded_files['domain_map']:
#             st.metric("Domain Map", "✅ Uploaded")
#         else:
#             st.metric("Domain Map", "❌ Not Uploaded")
        
#         if st.session_state.uploaded_files['interviews']:
#             st.metric("Interviews", f"{len(st.session_state.uploaded_files['interviews'])} files")
#         else:
#             st.metric("Interviews", "❌ None")
    
#     # Navigation
#     st.divider()
#     col_nav1, col_nav2, col_nav3 = st.columns(3)
    
#     with col_nav1:
#         if st.button("💾 Save Progress"):
#             st.success("Progress saved!")
    
#     with col_nav3:
#         if st.button("Continue to Scanning →", type="primary"):
#             if validate_phase_1():
#                 complete_phase(1)
#                 st.session_state.current_phase = 2
#                 st.rerun()

# def phase_2_scanning():
#     st.header("Phase 2: Horizon Scanning 📡")
#     st.write("Identify signals of change using STEEPV framework and Futures Triangle")
    
#     # Upload Signals
#     st.subheader("📡 Upload Signals")
#     signals_files = st.file_uploader(
#         "Upload signals, trends, and emerging issues",
#         type=['pdf', 'doc', 'docx', 'xlsx', 'xls', 'csv', 'txt'],
#         accept_multiple_files=True,
#         key="signals"
#     )
    
#     if signals_files:
#         st.session_state.uploaded_files['signals'] = signals_files
#         st.success(f"📁 {len(signals_files)} signal files uploaded")
    
#     # AI Scan
#     st.markdown("""
#     <div class="ai-card">
#         <h4>🔍 AI-Powered Signal Detection</h4>
#         <p>Automatically scan for signals related to your domain map from Phase 1</p>
#     </div>
#     """, unsafe_allow_html=True)
    
#     if st.button("🔍 Scan for Signals"):
#         scan_signals()
    
#     # STEEPV Framework
#     st.subheader("📊 STEEPV Analysis")
    
#     steepv_categories = {
#         'Social': 'social',
#         'Technological': 'technological', 
#         'Economic': 'economic',
#         'Environmental': 'environmental',
#         'Political': 'political',
#         'Values': 'values'
#     }
    
#     steepv_data = {}
    
#     col1, col2 = st.columns(2)
#     categories = list(steepv_categories.items())
    
#     for i, (category, key) in enumerate(categories):
#         column = col1 if i % 2 == 0 else col2
#         with column:
#             st.markdown(f"**{category[0]}{category[1:].lower()}**")
#             steepv_data[key] = st.text_area(
#                 f"Add {category.lower()} signals and trends:",
#                 value=st.session_state.project_data.get(f'steepv_{key}', ''),
#                 height=120,
#                 key=f"steepv_{key}"
#             )
#             st.session_state.project_data[f'steepv_{key}'] = steepv_data[key]
    
#     # Futures Triangle
#     st.subheader("🔺 Futures Triangle")
    
#     if st.button("🔺 Generate Futures Triangle Analysis"):
#         generate_futures_triangle()
    
#     if 'futures_triangle' in st.session_state.generated_content:
#         st.write("**Three Forces Shaping the Future:**")
        
#         col_past, col_present, col_future = st.columns(3)
        
#         with col_past:
#             st.markdown("""
#             <div style="border-top: 4px solid #e74c3c; padding: 1rem; background: white; border-radius: 8px;">
#                 <h4>⚓ Weight of the Past</h4>
#                 <p style="font-size: 0.875rem; color: #666;">Obstacles, challenges, and things of value to be preserved</p>
#             </div>
#             """, unsafe_allow_html=True)
            
#             past_content = st.text_area(
#                 "Factors from the past:",
#                 value=st.session_state.project_data.get('futures_past', ''),
#                 height=200,
#                 key="futures_past"
#             )
#             st.session_state.project_data['futures_past'] = past_content
        
#         with col_present:
#             st.markdown("""
#             <div style="border-top: 4px solid #3498db; padding: 1rem; background: white; border-radius: 8px;">
#                 <h4>➡️ Push of the Present</h4>
#                 <p style="font-size: 0.875rem; color: #666;">Trends, strong signals, and drivers</p>
#             </div>
#             """, unsafe_allow_html=True)
            
#             present_content = st.text_area(
#                 "Current trends and drivers:",
#                 value=st.session_state.project_data.get('futures_present', ''),
#                 height=200,
#                 key="futures_present"
#             )
#             st.session_state.project_data['futures_present'] = present_content
        
#         with col_future:
#             st.markdown("""
#             <div style="border-top: 4px solid #2ecc71; padding: 1rem; background: white; border-radius: 8px;">
#                 <h4>🎯 Pull of the Future</h4>
#                 <p style="font-size: 0.875rem; color: #666;">Images of the future, weak signals, and emerging issues</p>
#             </div>
#             """, unsafe_allow_html=True)
            
#             future_content = st.text_area(
#                 "Future visions and emerging possibilities:",
#                 value=st.session_state.project_data.get('futures_future', ''),
#                 height=200,
#                 key="futures_future"
#             )
#             st.session_state.project_data['futures_future'] = future_content
    
#     # Navigation
#     st.divider()
#     col_nav1, col_nav2, col_nav3 = st.columns(3)
    
#     with col_nav1:
#         if st.button("← Back to Framing"):
#             st.session_state.current_phase = 1
#             st.rerun()
    
#     with col_nav3:
#         if st.button("Continue to Futuring →", type="primary"):
#             complete_phase(2)
#             st.session_state.current_phase = 3
#             st.rerun()

# def phase_3_futuring():
#     st.header("Phase 3: Futuring ⚡")
#     st.write("Develop drivers, uncertainties, and alternative scenarios")
    
#     # Drivers and Uncertainties
#     st.subheader("⚡ Key Drivers & Uncertainties")
    
#     st.markdown("""
#     <div class="ai-card">
#         <h4>🤖 AI-Generated Drivers Analysis</h4>
#         <p>Identify key forces shaping the future</p>
#     </div>
#     """, unsafe_allow_html=True)
    
#     if st.button("⚡ Generate Drivers & Uncertainties"):
#         generate_drivers()
    
#     if 'drivers' in st.session_state.generated_content:
#         st.subheader("Key Forces Identified")
        
#         col1, col2, col3 = st.columns(3)
        
#         with col1:
#             st.markdown("""
#             <div class="signal-card">
#                 <h4>🔄 Key Driver: Climate Change</h4>
#                 <p>Increasing temperatures and changing precipitation patterns affecting agricultural productivity</p>
#             </div>
#             """, unsafe_allow_html=True)
        
#         with col2:
#             st.markdown("""
#             <div class="signal-card weak">
#                 <h4>❓ Critical Uncertainty: Technology Adoption</h4>
#                 <p>Rate and extent of digital technology adoption in rural farming communities</p>
#             </div>
#             """, unsafe_allow_html=True)
        
#         with col3:
#             st.markdown("""
#             <div class="signal-card strong">
#                 <h4>🔄 Key Driver: Market Integration</h4>
#                 <p>ASEAN economic integration and trade agreements opening new markets</p>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Scenario Development
#     st.subheader("🎯 Alternative Futures Scenarios")
    
#     st.write("**Scenario Framework Setup**")
#     st.write("Select two critical uncertainties to create your scenario matrix:")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         uncertainty_1 = st.selectbox(
#             "Uncertainty 1 (X-axis)",
#             ["Technology Adoption Rate", "Climate Impact Severity", "Economic Integration Level"],
#             key="uncertainty_1"
#         )
    
#     with col2:
#         uncertainty_2 = st.selectbox(
#             "Uncertainty 2 (Y-axis)",
#             ["Government Policy Support", "International Cooperation", "Resource Availability"],
#             key="uncertainty_2"
#         )
    
#     if st.button("🎯 Generate Scenarios"):
#         generate_scenarios()
    
#     if 'scenarios' in st.session_state.generated_content:
#         st.subheader("Four Alternative Scenarios")
        
#         scenarios = [
#             ("Digital Harvest", "High tech adoption + Strong policy support", "#e8f5e8"),
#             ("Traditional Resilience", "Low tech adoption + Strong policy support", "#fff3e0"),
#             ("Market Innovation", "High tech adoption + Weak policy support", "#e3f2fd"),
#             ("Subsistence Struggle", "Low tech adoption + Weak policy support", "#ffebee")
#         ]
        
#         col1, col2 = st.columns(2)
        
#         for i, (title, description, color) in enumerate(scenarios):
#             column = col1 if i % 2 == 0 else col2
#             with column:
#                 st.markdown(f"""
#                 <div style="background: {color}; padding: 1.5rem; border-radius: 8px; margin: 0.5rem 0; text-align: center; border: 2px solid #e0e0e0;">
#                     <h4>{title}</h4>
#                     <p>{description}</p>
#                 </div>
#                 """, unsafe_allow_html=True)
        
#         # Scenario selection for detailed analysis
#         st.write("**Select scenario for detailed analysis:**")
#         selected_scenario = st.selectbox(
#             "Choose scenario",
#             [s[0] for s in scenarios],
#             key="selected_scenario"
#         )
#         st.session_state.project_data['selected_scenario'] = selected_scenario
    
#     # Navigation
#     st.divider()
#     col_nav1, col_nav2, col_nav3 = st.columns(3)
    
#     with col_nav1:
#         if st.button("← Back to Scanning"):
#             st.session_state.current_phase = 2
#             st.rerun()
    
#     with col_nav3:
#         if st.button("Continue to Visioning →", type="primary"):
#             complete_phase(3)
#             st.session_state.current_phase = 4
#             st.rerun()

# def phase_4_visioning():
#     st.header("Phase 4: Visioning 🔮")
#     st.write("Explore impacts and implications of scenarios")
    
#     # Scenario Selection
#     selected_scenario = st.session_state.project_data.get('selected_scenario', 'Digital Harvest')
#     st.subheader(f"📊 Analyzing: {selected_scenario} Scenario")
    
#     # Impact Analysis
#     st.markdown("""
#     <div class="ai-card">
#         <h4>📊 AI-Generated Impact Assessment</h4>
#         <p>Analyze near-term and long-term implications</p>
#     </div>
#     """, unsafe_allow_html=True)
    
#     if st.button("📊 Generate Impact Analysis"):
#         generate_impact_analysis()
    
#     if 'impact_analysis' in st.session_state.generated_content:
#         st.subheader("Timeline of Impacts")
        
#         # Timeline visualization using plotly
#         timeline_data = [
#             ("2025-2027", "Near-term Impacts", "Initial technology investment costs, Digital literacy training needs, Early adopter advantages"),
#             ("2028-2032", "Mid-term Implications", "Productivity gains materialization, Market structure transformation, Rural employment shifts"),
#             ("2033-2040", "Long-term Transformations", "Food system resilience achieved, Export competitiveness established, Sustainable practices normalized")
#         ]
        
#         for period, phase, impacts in timeline_data:
#             st.markdown(f"""
#             <div class="phase-card">
#                 <h4>{period}: {phase}</h4>
#                 <p>{impacts}</p>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Stakeholder Implications
#     st.subheader("👥 Stakeholder Implications")
    
#     stakeholders = [
#         ("👨‍🌾 Farmers", "Need for reskilling, access to credit for technology, potential income increases"),
#         ("🏛️ Government", "Infrastructure investment requirements, policy framework updates, subsidy restructuring"),
#         ("🏪 Private Sector", "New market opportunities, supply chain modernization, investment potential"),
#         ("🌍 International Partners", "Technology transfer programs, capacity building support, trade facilitation")
#     ]
    
#     col1, col2 = st.columns(2)
    
#     for i, (stakeholder, implication) in enumerate(stakeholders):
#         column = col1 if i % 2 == 0 else col2
#         with column:
#             st.markdown(f"""
#             <div class="signal-card">
#                 <h4>{stakeholder}</h4>
#                 <p>{implication}</p>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Impact Matrix
#     st.subheader("📊 Impact Matrix")
    
#     impact_areas = ["Economic", "Social", "Environmental", "Political", "Technological"]
#     time_horizons = ["Near-term (1-3 years)", "Mid-term (4-7 years)", "Long-term (8-15 years)"]
    
#     df_impacts = pd.DataFrame(index=impact_areas, columns=time_horizons)
    
#     # Sample data
#     sample_impacts = {
#         "Economic": ["Investment costs", "Productivity gains", "Market leadership"],
#         "Social": ["Training needs", "Skill development", "Rural transformation"],
#         "Environmental": ["Resource use", "Sustainability", "Climate resilience"],
#         "Political": ["Policy updates", "Governance", "Regional influence"],
#         "Technological": ["Adoption", "Integration", "Innovation leadership"]
#     }
    
#     for area in impact_areas:
#         for i, horizon in enumerate(time_horizons):
#             df_impacts.loc[area, horizon] = sample_impacts[area][i]
    
#     st.dataframe(df_impacts, use_container_width=True)
    
#     # Navigation
#     st.divider()
#     col_nav1, col_nav2, col_nav3 = st.columns(3)
    
#     with col_nav1:
#         if st.button("← Back to Futuring"):
#             st.session_state.current_phase = 3
#             st.rerun()
    
#     with col_nav3:
#         if st.button("Continue to Designing →", type="primary"):
#             complete_phase(4)
#             st.session_state.current_phase = 5
#             st.rerun()

# def phase_5_designing():
#     st.header("Phase 5: Designing 📋")
#     st.write("Analyze risks, resources, and develop policy recommendations")
    
#     # Risk Analysis
#     st.subheader("⚠️ Risk Assessment")
    
#     st.markdown("""
#     <div class="ai-card">
#         <h4>⚠️ AI-Powered Risk Analysis</h4>
#         <p>Identify and evaluate potential risks across scenarios</p>
#     </div>
#     """, unsafe_allow_html=True)
    
#     if st.button("⚠️ Generate Risk Analysis"):
#         generate_risk_analysis()
    
#     if 'risk_analysis' in st.session_state.generated_content:
#         risks = [
#             ("High Risk", "Technology Adoption Barriers", 
#              "Limited digital literacy and infrastructure in rural areas could prevent equitable access to agricultural technologies.",
#              "Comprehensive training programs and phased technology rollout", "#ffebee"),
#             ("Medium Risk", "Climate Volatility",
#              "Unpredictable weather patterns may disrupt traditional and modern farming practices.",
#              "Diversification strategies and climate-resilient crop varieties", "#fff3e0"),
#             ("Low Risk", "Market Competition",
#              "Increased regional competition as neighboring countries also modernize agriculture.",
#              "Focus on unique value propositions and quality standards", "#e8f5e9")
#         ]
        
#         for priority, title, description, mitigation, color in risks:
#             st.markdown(f"""
#             <div style="background: {color}; border: 1px solid #e0e0e0; border-radius: 8px; padding: 1.5rem; margin: 1rem 0;">
#                 <span style="background: {color}; color: #333; padding: 0.25rem 0.75rem; border-radius: 20px; font-size: 0.875rem; font-weight: 500;">{priority}</span>
#                 <h4>{title}</h4>
#                 <p>{description}</p>
#                 <p><strong>Mitigation:</strong> {mitigation}</p>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Resource Requirements
#     st.subheader("💰 Resource Analysis")
    
#     st.write("**Resource Requirements Matrix**")
    
#     resource_categories = {
#         "Financial": ["$500M technology fund", "Subsidy restructuring", "PPP investments"],
#         "Human Capital": ["10,000 extension workers", "Digital literacy trainers", "Technical specialists"],
#         "Infrastructure": ["Rural broadband", "Storage facilities", "Transport networks"],
#         "Institutional": ["Policy frameworks", "Regulatory updates", "Coordination bodies"],
#         "Natural Resources": ["Water management", "Soil conservation", "Biodiversity protection"],
#         "Technology": ["IoT sensors", "Data platforms", "Mobile applications"]
#     }
    
#     col1, col2, col3 = st.columns(3)
#     categories = list(resource_categories.items())
    
#     for i, (category, resources) in enumerate(categories):
#         if i % 3 == 0:
#             column = col1
#         elif i % 3 == 1:
#             column = col2
#         else:
#             column = col3
            
#         with column:
#             st.markdown(f"""
#             <div class="signal-card">
#                 <h4>{category}</h4>
#                 <ul>
#                     {''.join([f'<li>{resource}</li>' for resource in resources])}
#                 </ul>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Policy Recommendations
#     st.subheader("📋 Policy Recommendations")
    
#     st.markdown("""
#     <div class="ai-card">
#         <h4>📋 AI-Generated Policy Options</h4>
#         <p>Strategic recommendations based on scenario analysis</p>
#     </div>
#     """, unsafe_allow_html=True)
    
#     if st.button("📋 Generate Policy Recommendations"):
#         generate_policy_recommendations()
    
#     if 'policy_recommendations' in st.session_state.generated_content:
#         policies = [
#             ("Priority 1", "National Digital Agriculture Strategy", 
#              "Develop comprehensive framework for agricultural digitalization",
#              ["Technology adoption incentives", "Public-private partnerships", "Rural connectivity targets"],
#              "Q3 2025 - Q2 2026", "Ministry of Agriculture", "#ffebee"),
#             ("Priority 2", "Farmer Capacity Building Program",
#              "Launch nationwide training initiative covering:",
#              ["Digital literacy basics", "Precision agriculture techniques", "Market access platforms"],
#              "Q1 2026 - Q4 2027", "Ministry of Education & Agriculture", "#fff3e0"),
#             ("Priority 3", "Infrastructure Development Plan",
#              "Modernize rural infrastructure to support digital transformation",
#              ["Broadband expansion", "Storage facility upgrades", "Transport network improvement"],
#              "Q2 2025 - Q4 2028", "Ministry of Public Works", "#e8f5e9")
#         ]
        
#         for priority, title, description, items, timeline, agency, color in policies:
#             st.markdown(f"""
#             <div style="background: {color}; border: 1px solid #e0e0e0; border-radius: 8px; padding: 1.5rem; margin: 1rem 0;">
#                 <span style="background: {color}; color: #333; padding: 0.25rem 0.75rem; border-radius: 20px; font-size: 0.875rem; font-weight: 500;">{priority}</span>
#                 <h4>{title}</h4>
#                 <p>{description}</p>
#                 <ul>
#                     {''.join([f'<li>{item}</li>' for item in items])}
#                 </ul>
#                 <p><strong>Timeline:</strong> {timeline}</p>
#                 <p><strong>Lead Agency:</strong> {agency}</p>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Implementation Timeline
#     st.subheader("📅 Implementation Timeline")
    
#     if st.button("📅 Generate Implementation Timeline"):
#         # Create timeline visualization
#         timeline_df = pd.DataFrame({
#             'Task': ['Policy Framework', 'Capacity Building', 'Infrastructure', 'Technology Rollout', 'Monitoring & Evaluation'],
#             'Start': ['2025-Q3', '2026-Q1', '2025-Q2', '2026-Q3', '2027-Q1'],
#             'Duration': [4, 8, 14, 6, 12],
#             'Priority': ['High', 'High', 'Medium', 'High', 'Low']
#         })
        
#         st.dataframe(timeline_df, use_container_width=True)
        
#         # Gantt chart simulation
#         fig = px.bar(timeline_df, x='Duration', y='Task', orientation='h',
#                     color='Priority', title='Policy Implementation Timeline')
#         st.plotly_chart(fig, use_container_width=True)
    
#     # Navigation
#     st.divider()
#     col_nav1, col_nav2, col_nav3 = st.columns(3)
    
#     with col_nav1:
#         if st.button("← Back to Visioning"):
#             st.session_state.current_phase = 4
#             st.rerun()
    
#     with col_nav3:
#         if st.button("Continue to Adapting →", type="primary"):
#             complete_phase(5)
#             st.session_state.current_phase = 6
#             st.rerun()

# def phase_6_adapting():
#     st.header("Phase 6: Adapting 🌐")
#     st.write("Communicate outcomes and build foresight ecosystem")
    
#     # Communication Strategy
#     st.subheader("📢 Communication Strategy")
    
#     communication_options = [
#         ("📊 Executive Summary", "2-page brief for senior leadership highlighting key findings and urgent actions"),
#         ("📑 Full Report", "Comprehensive documentation of methodology, findings, and recommendations"),
#         ("🎯 Action Plan", "Implementation roadmap with timelines, responsibilities, and milestones"),
#         ("🎥 Presentation", "Slide deck for stakeholder presentations")
#     ]
    
#     col1, col2 = st.columns(2)
    
#     for i, (title, description) in enumerate(communication_options):
#         column = col1 if i % 2 == 0 else col2
#         with column:
#             st.markdown(f"""
#             <div class="signal-card">
#                 <h4>{title}</h4>
#                 <p>{description}</p>
#                 <button style="background: #1976d2; color: white; border: none; padding: 0.5rem 1rem; border-radius: 4px; margin-top: 0.5rem;">Generate</button>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Stakeholder Engagement Plan
#     st.subheader("👥 Stakeholder Engagement Plan")
    
#     engagement_timeline = [
#         ("Week 1", "High-Level Briefing", "Present findings to steering committee and senior government officials"),
#         ("Week 2-3", "Sector Workshops", "Detailed sessions with agriculture, technology, and finance sectors"),
#         ("Week 4", "Public Forum", "Open dialogue with civil society and farmer organizations"),
#         ("Week 5-6", "Implementation Planning", "Detailed planning sessions with implementing agencies")
#     ]
    
#     for week, title, description in engagement_timeline:
#         st.markdown(f"""
#         <div style="display: flex; gap: 2rem; margin: 1rem 0; padding: 1rem; background: #f5f7fa; border-radius: 8px;">
#             <div style="min-width: 120px; text-align: right; font-weight: 500; color: #1976d2;">
#                 {week}
#             </div>
#             <div style="flex: 1;">
#                 <h4>{title}</h4>
#                 <p>{description}</p>
#             </div>
#         </div>
#         """, unsafe_allow_html=True)
    
#     # Foresight Ecosystem
#     st.subheader("🌐 Building Foresight Ecosystem")
    
#     st.markdown("""
#     <div class="ai-card">
#         <h4>🌐 Ecosystem Development Plan</h4>
#         <p>Establish sustainable foresight capabilities</p>
#     </div>
#     """, unsafe_allow_html=True)
    
#     if st.button("🌐 Generate Ecosystem Plan"):
#         generate_ecosystem_plan()
    
#     if 'ecosystem_plan' in st.session_state.generated_content:
#         ecosystem_components = [
#             ("🏛️ Institutional Framework", [
#                 "National Foresight Unit establishment",
#                 "Cross-ministry coordination mechanism", 
#                 "Annual foresight review process"
#             ]),
#             ("🎓 Capacity Building", [
#                 "Foresight training programs",
#                 "International partnerships",
#                 "Knowledge sharing platforms"
#             ]),
#             ("🔄 Continuous Monitoring", [
#                 "Signal tracking system",
#                 "Quarterly trend updates",
#                 "Scenario review cycles"
#             ])
#         ]
        
#         col1, col2, col3 = st.columns(3)
#         columns = [col1, col2, col3]
        
#         for i, (component, items) in enumerate(ecosystem_components):
#             with columns[i]:
#                 st.markdown(f"""
#                 <div class="signal-card">
#                     <h4>{component}</h4>
#                     <ul>
#                         {''.join([f'<li>{item}</li>' for item in items])}
#                     </ul>
#                 </div>
#                 """, unsafe_allow_html=True)
    
#     # Project Summary Dashboard
#     st.subheader("📊 Project Summary Dashboard")
    
#     # Key metrics
#     col1, col2, col3, col4 = st.columns(4)
    
#     with col1:
#         st.metric("Phases Completed", f"{len(st.session_state.completed_phases)}/6")
    
#     with col2:
#         st.metric("Files Uploaded", sum(len(files) if isinstance(files, list) else (1 if files else 0) 
#                                       for files in st.session_state.uploaded_files.values()))
    
#     with col3:
#         st.metric("Content Generated", len(st.session_state.generated_content))
    
#     with col4:
#         st.metric("Scenarios Developed", 4 if 'scenarios' in st.session_state.generated_content else 0)
    
#     # Export Options
#     st.subheader("📥 Export Project Outputs")
    
#     export_options = [
#         ("📄 PDF Report", "Professional formatted report with all findings", "Export PDF"),
#         ("📊 Data Package", "Raw data, analysis files, and visualizations", "Export Data"),
#         ("🎥 Presentation", "Slide deck for stakeholder presentations", "Export Slides"),
#         ("💾 Project File", "Complete project data for future reference", "Export Project")
#     ]
    
#     col1, col2 = st.columns(2)
    
#     for i, (title, description, button_text) in enumerate(export_options):
#         column = col1 if i % 2 == 0 else col2
#         with column:
#             st.markdown(f"""
#             <div class="signal-card">
#                 <h4>{title}</h4>
#                 <p>{description}</p>
#             </div>
#             """, unsafe_allow_html=True)
#             if st.button(button_text, key=f"export_{i}"):
#                 export_content(title.split()[1].lower())
    
#     # Project Completion
#     st.divider()
#     st.subheader("🎉 Project Completion")
    
#     if len(st.session_state.completed_phases) == 5:  # All phases except current
#         st.success("🎉 Congratulations! You have completed the DRI Foresight Framework process.")
        
#         if st.button("✅ Complete Project", type="primary"):
#             complete_phase(6)
#             st.balloons()
#             st.success("🎊 Project completed successfully! All outputs are ready for implementation.")
#     else:
#         st.info("Complete all previous phases to finish the project.")
    
#     # Navigation
#     st.divider()
#     col_nav1, col_nav2 = st.columns(2)
    
#     with col_nav1:
#         if st.button("← Back to Designing"):
#             st.session_state.current_phase = 5
#             st.rerun()

# # Helper Functions
# def complete_phase(phase_num):
#     """Mark a phase as completed"""
#     if phase_num not in st.session_state.completed_phases:
#         st.session_state.completed_phases.append(phase_num)

# def validate_phase_1():
#     """Validate that Phase 1 requirements are met"""
#     return (st.session_state.project_data.get('name') and 
#             st.session_state.project_data.get('domain'))

# def generate_domain_map():
#     """Generate AI domain map content"""
#     with st.spinner("🤖 Generating domain map..."):
#         import time
#         time.sleep(2)  # Simulate AI processing
        
#         domain_map_content = """
# **Central Domain: Future of Food Security in Lao PDR**

# **Sub-domains:**

# 1. **Agricultural Production & Resources**
#    - Climate change impacts and adaptation
#    - Sustainable farming practices
#    - Crop diversification strategies
#    - Water resource management

# 2. **Technology & Innovation**
#    - Digital agriculture platforms
#    - Precision farming technologies
#    - Agricultural biotechnology
#    - Mobile technology adoption

# 3. **Market Systems & Value Chains**
#    - Supply chain infrastructure
#    - Export market development
#    - Price stabilization mechanisms
#    - Regional trade integration

# 4. **Policy & Governance**
#    - Food security strategies
#    - Agricultural subsidies
#    - Land tenure policies
#    - Regulatory frameworks

# 5. **Human Capital & Knowledge**
#    - Farmer education and training
#    - Extension services
#    - Youth engagement in agriculture
#    - Traditional knowledge preservation
#         """
        
#         st.session_state.generated_content['domain_map'] = domain_map_content
#         st.success("✅ Domain map generated successfully!")

# def refine_domain_map():
#     """Refine existing domain map"""
#     with st.spinner("🔧 Refining domain map..."):
#         import time
#         time.sleep(1)
        
#         if 'domain_map' not in st.session_state.generated_content:
#             generate_domain_map()
        
#         st.success("✅ Domain map refined based on uploaded content!")

# def analyze_interviews():
#     """Analyze interview data"""
#     with st.spinner("📊 Analyzing interview data..."):
#         import time
#         time.sleep(2)
        
#         st.session_state.generated_content['interview_analysis'] = True
#         st.success("✅ Interview analysis completed!")

# def scan_signals():
#     """Scan for signals using AI"""
#     with st.spinner("🔍 Scanning for signals..."):
#         import time
#         time.sleep(2)
        
#         st.session_state.generated_content['signals_scan'] = True
#         st.success("✅ Signal scanning completed!")

# def generate_futures_triangle():
#     """Generate futures triangle analysis"""
#     with st.spinner("🔺 Generating futures triangle..."):
#         import time
#         time.sleep(2)
        
#         st.session_state.generated_content['futures_triangle'] = True
#         st.success("✅ Futures triangle analysis generated!")

# def generate_drivers():
#     """Generate drivers and uncertainties"""
#     with st.spinner("⚡ Analyzing drivers and uncertainties..."):
#         import time
#         time.sleep(2)
        
#         st.session_state.generated_content['drivers'] = True
#         st.success("✅ Drivers and uncertainties identified!")

# def generate_scenarios():
#     """Generate alternative scenarios"""
#     with st.spinner("🎯 Creating scenarios..."):
#         import time
#         time.sleep(2)
        
#         st.session_state.generated_content['scenarios'] = True
#         st.success("✅ Four alternative scenarios created!")

# def generate_impact_analysis():
#     """Generate impact analysis"""
#     with st.spinner("📊 Analyzing impacts..."):
#         import time
#         time.sleep(2)
        
#         st.session_state.generated_content['impact_analysis'] = True
#         st.success("✅ Impact analysis completed!")

# def generate_risk_analysis():
#     """Generate risk analysis"""
#     with st.spinner("⚠️ Analyzing risks..."):
#         import time
#         time.sleep(2)
        
#         st.session_state.generated_content['risk_analysis'] = True
#         st.success("✅ Risk analysis completed!")

# def generate_policy_recommendations():
#     """Generate policy recommendations"""
#     with st.spinner("📋 Creating policy recommendations..."):
#         import time
#         time.sleep(2)
        
#         st.session_state.generated_content['policy_recommendations'] = True
#         st.success("✅ Policy recommendations generated!")

# def generate_ecosystem_plan():
#     """Generate ecosystem development plan"""
#     with st.spinner("🌐 Creating ecosystem plan..."):
#         import time
#         time.sleep(2)
        
#         st.session_state.generated_content['ecosystem_plan'] = True
#         st.success("✅ Foresight ecosystem plan created!")

# def export_content(content_type):
#     """Export project content"""
#     st.success(f"✅ {content_type.title()} export initiated! Download will begin shortly.")

# def export_project():
#     """Export complete project data"""
#     project_summary = {
#         'project_name': st.session_state.project_data.get('name', 'Unnamed Project'),
#         'domain': st.session_state.project_data.get('domain', 'Not specified'),
#         'completed_phases': len(st.session_state.completed_phases),
#         'total_phases': 6,
#         'generated_content': list(st.session_state.generated_content.keys()),
#         'uploaded_files': {k: len(v) if isinstance(v, list) else (1 if v else 0) 
#                           for k, v in st.session_state.uploaded_files.items()}
#     }
    
#     st.json(project_summary)
#     st.success("📥 Project data exported!")

# def reset_project():
#     """Reset all project data"""
#     st.session_state.current_phase = 1
#     st.session_state.completed_phases = []
#     st.session_state.project_data = {}
#     st.session_state.uploaded_files = {
#         'domain_map': None,
#         'interviews': [],
#         'signals': [],
#         'data': []
#     }
#     st.session_state.generated_content = {}
#     st.success("🗑️ Project reset successfully!")
#     st.rerun()

# # Run the main application
# if __name__ == "__main__":
#     main()


    












import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import io
import base64
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="DRI Foresight Framework",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1a237e 0%, #3f51b5 100%);
        color: white;
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
    }
    
    .phase-card {
        background: white;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .ai-card {
        background: #f5f7fa;
        border: 1px solid #e0e0e0;
        border-left: 4px solid #673ab7;
        border-radius: 8px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    
    .signal-card {
        background: #f8f9fa;
        border-left: 4px solid #1976d2;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 4px;
    }
    
    .signal-card.weak {
        border-left-color: #ff9800;
    }
    
    .signal-card.strong {
        border-left-color: #4caf50;
    }
    
    .policy-card {
        background: #f8f9fa;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    
    .priority-high {
        background: #ffebee;
        color: #c62828;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.875rem;
        font-weight: 500;
    }
    
    .priority-medium {
        background: #fff3e0;
        color: #e65100;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.875rem;
        font-weight: 500;
    }
    
    .priority-low {
        background: #e8f5e9;
        color: #2e7d32;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.875rem;
        font-weight: 500;
    }
    
    .completed-phase {
        color: #4caf50;
        font-weight: bold;
    }
    
    .current-phase {
        color: #1976d2;
        font-weight: bold;
        background: #e3f2fd;
        padding: 0.5rem;
        border-radius: 4px;
    }
    
    .metric-card {
        background: white;
        border-radius: 8px;
        padding: 1rem;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
def init_session_state():
    if 'current_phase' not in st.session_state:
        st.session_state.current_phase = 1
    if 'completed_phases' not in st.session_state:
        st.session_state.completed_phases = []
    if 'project_data' not in st.session_state:
        st.session_state.project_data = {}
    if 'uploaded_files' not in st.session_state:
        st.session_state.uploaded_files = {
            'domain_map': None,
            'interviews': [],
            'signals': [],
            'data': []
        }
    if 'generated_content' not in st.session_state:
        st.session_state.generated_content = {}

init_session_state()

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🔮 DRI Foresight Framework</h1>
        <p>Strategic Foresight for Policy Development</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar navigation
    with st.sidebar:
        st.header("📋 Project Progress")
        
        # Progress bar
        total_phases = 6
        progress = len(st.session_state.completed_phases) / total_phases
        st.progress(progress)
        st.write(f"{len(st.session_state.completed_phases)}/{total_phases} phases completed ({progress*100:.0f}%)")
        
        st.header("🗺️ Navigation")
        
        phases = [
            ("1️⃣ Framing", 1),
            ("2️⃣ Horizon Scanning", 2)
        ]
        
        for phase_name, phase_num in phases:
            if phase_num in st.session_state.completed_phases:
                st.markdown(f"✅ **{phase_name}**")
            elif phase_num == st.session_state.current_phase:
                st.markdown(f"▶️ **{phase_name}** (Current)")
            else:
                st.write(f"⏳ {phase_name}")
        
        st.header("🔧 Actions")
        if st.button("📥 Export Project"):
            export_project()
        
        if st.button("🗑️ Reset Project"):
            if st.checkbox("Confirm reset"):
                reset_project()
    
    # Main content based on current phase
    if st.session_state.current_phase == 1:
        phase_1_framing()
    elif st.session_state.current_phase == 2:
        phase_2_scanning()
    elif st.session_state.current_phase == 3:
        phase_3_futuring()
    elif st.session_state.current_phase == 4:
        phase_4_visioning()
    elif st.session_state.current_phase == 5:
        phase_5_designing()
    elif st.session_state.current_phase == 6:
        phase_6_adapting()

def phase_1_framing():
    st.header("Phase 1: Framing 🎯")
    st.write("Define the project scope, domain, and establish baseline understanding")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Project Setup
        st.subheader("📝 Project Setup")
        
        project_name = st.text_input("1. Project Name", 
                                   value=st.session_state.project_data.get('name', ''),
                                   placeholder="Enter project name")
        if project_name:
            st.session_state.project_data['name'] = project_name
        
        # Domain Selection
        st.write("2. Domain Focus")
        domain_options = [
            "Choose from past projects or create new...",
            "Food Security & Self-Sufficiency in Lao PDR",
            "Human Capital & TVET Development", 
            "SMEs & Fiscal Policy Reform",
            "Renewable Energy Transition",
            "Digital Economy Transformation",
            "Create New Domain"
        ]
        
        selected_domain = st.selectbox("Select Domain", domain_options)
        
        if selected_domain == "Create New Domain":
            new_domain = st.text_input("Enter new domain focus")
            if new_domain:
                st.session_state.project_data['domain'] = new_domain
        elif selected_domain != domain_options[0]:
            st.session_state.project_data['domain'] = selected_domain
        
        # Upload Draft Domain Map
        st.subheader("🗺️ Upload Draft Domain Map")
        domain_map_file = st.file_uploader(
            "Upload existing domain map",
            type=['pdf', 'doc', 'docx', 'ppt', 'pptx', 'jpg', 'jpeg', 'png'],
            key="domain_map"
        )
        
        if domain_map_file:
            st.session_state.uploaded_files['domain_map'] = domain_map_file
            st.success(f"✅ Uploaded: {domain_map_file.name}")
        
        # AI Domain Map Generation
        st.markdown("""
        <div class="ai-card">
            <h4>🤖 AI-Enhanced Domain Map</h4>
            <p>Generate or refine domain map based on uploaded draft and selected focus</p>
        </div>
        """, unsafe_allow_html=True)
        
        col_gen, col_refine = st.columns(2)
        with col_gen:
            if st.button("🤖 Generate Domain Map"):
                generate_domain_map()
        
        with col_refine:
            if st.session_state.uploaded_files['domain_map']:
                if st.button("🔧 Refine Existing Map"):
                    refine_domain_map()
        
        # Display generated domain map
        if 'domain_map' in st.session_state.generated_content:
            st.subheader("Generated Domain Map")
            domain_map_content = st.session_state.generated_content['domain_map']
            
            edited_content = st.text_area(
                "Domain Map (editable):",
                value=domain_map_content,
                height=300,
                key="domain_map_edit"
            )
            st.session_state.generated_content['domain_map'] = edited_content
        
        # Interview Data Upload
        st.subheader("🎤 Interview Data")
        interview_files = st.file_uploader(
            "Upload interview transcripts or summaries",
            type=['pdf', 'doc', 'docx', 'xlsx', 'xls', 'txt', 'mp3', 'wav', 'm4a'],
            accept_multiple_files=True,
            key="interviews"
        )
        
        if interview_files:
            st.session_state.uploaded_files['interviews'] = interview_files
            st.write(f"📁 {len(interview_files)} files uploaded")
            for file in interview_files:
                st.write(f"• {file.name}")
            
            if st.button("📊 Analyze Interview Data"):
                analyze_interviews()
        
        # Display interview analysis
        if 'interview_analysis' in st.session_state.generated_content:
            st.subheader("Interview Analysis Results")
            col_challenges, col_opportunities, col_visions = st.columns(3)
            
            with col_challenges:
                st.markdown("""
                <div class="signal-card">
                    <h4>🎯 Top Challenges</h4>
                    <ul>
                        <li>Limited technology access</li>
                        <li>Climate change impacts</li>
                        <li>Market connectivity</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
            
            with col_opportunities:
                st.markdown("""
                <div class="signal-card">
                    <h4>💡 Key Opportunities</h4>
                    <ul>
                        <li>ASEAN integration</li>
                        <li>Youth engagement</li>
                        <li>Digital transformation</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
            
            with col_visions:
                st.markdown("""
                <div class="signal-card">
                    <h4>🔮 Future Visions</h4>
                    <ul>
                        <li>Food self-sufficiency</li>
                        <li>Export leadership</li>
                        <li>Sustainable practices</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
    
    with col2:
        # Quick stats
        st.subheader("📊 Quick Stats")
        
        if st.session_state.project_data.get('name'):
            st.metric("Project", "✅ Named")
        else:
            st.metric("Project", "❌ Unnamed")
        
        if st.session_state.project_data.get('domain'):
            st.metric("Domain", "✅ Selected")
        else:
            st.metric("Domain", "❌ Not Set")
        
        if st.session_state.uploaded_files['domain_map']:
            st.metric("Domain Map", "✅ Uploaded")
        else:
            st.metric("Domain Map", "❌ Not Uploaded")
        
        if st.session_state.uploaded_files['interviews']:
            st.metric("Interviews", f"{len(st.session_state.uploaded_files['interviews'])} files")
        else:
            st.metric("Interviews", "❌ None")
    
    # Navigation
    st.divider()
    col_nav1, col_nav2, col_nav3 = st.columns(3)
    
    with col_nav1:
        if st.button("💾 Save Progress"):
            st.success("Progress saved!")
    
    with col_nav3:
        if st.button("Continue to Scanning →", type="primary"):
            if validate_phase_1():
                complete_phase(1)
                st.session_state.current_phase = 2
                st.rerun()

def phase_2_scanning():
    st.header("Phase 2: Horizon Scanning 📡")
    st.write("Identify signals of change using STEEPV framework and Futures Triangle")
    
    # Upload Signals
    st.subheader("📡 Upload Signals")
    signals_files = st.file_uploader(
        "Upload signals, trends, and emerging issues",
        type=['pdf', 'doc', 'docx', 'xlsx', 'xls', 'csv', 'txt'],
        accept_multiple_files=True,
        key="signals"
    )
    
    if signals_files:
        st.session_state.uploaded_files['signals'] = signals_files
        st.success(f"📁 {len(signals_files)} signal files uploaded")
    
    # AI Scan
    st.markdown("""
    <div class="ai-card">
        <h4>🔍 AI-Powered Signal Detection</h4>
        <p>Automatically scan for signals related to your domain map from Phase 1</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🔍 Scan for Signals"):
        scan_signals()
    
    # STEEPV Framework
    st.subheader("📊 STEEPV Analysis")
    
    steepv_categories = {
        'Social': 'social',
        'Technological': 'technological', 
        'Economic': 'economic',
        'Environmental': 'environmental',
        'Political': 'political',
        'Values': 'values'
    }
    
    steepv_data = {}
    
    col1, col2 = st.columns(2)
    categories = list(steepv_categories.items())
    
    for i, (category, key) in enumerate(categories):
        column = col1 if i % 2 == 0 else col2
        with column:
            st.markdown(f"**{category[0]}{category[1:].lower()}**")
            steepv_data[key] = st.text_area(
                f"Add {category.lower()} signals and trends:",
                value=st.session_state.project_data.get(f'steepv_{key}', ''),
                height=120,
                key=f"steepv_{key}"
            )
            st.session_state.project_data[f'steepv_{key}'] = steepv_data[key]
    
    # Futures Triangle
    st.subheader("🔺 Futures Triangle")
    
    if st.button("🔺 Generate Futures Triangle Analysis"):
        generate_futures_triangle()
    
    if 'futures_triangle' in st.session_state.generated_content:
        st.write("**Three Forces Shaping the Future:**")
        
        col_past, col_present, col_future = st.columns(3)
        
        with col_past:
            st.markdown("""
            <div style="border-top: 4px solid #e74c3c; padding: 1rem; background: white; border-radius: 8px;">
                <h4>⚓ Weight of the Past</h4>
                <p style="font-size: 0.875rem; color: #666;">Obstacles, challenges, and things of value to be preserved</p>
            </div>
            """, unsafe_allow_html=True)
            
            past_content = st.text_area(
                "Factors from the past:",
                value=st.session_state.project_data.get('futures_past', ''),
                height=200,
                key="futures_past"
            )
            st.session_state.project_data['futures_past'] = past_content
        
        with col_present:
            st.markdown("""
            <div style="border-top: 4px solid #3498db; padding: 1rem; background: white; border-radius: 8px;">
                <h4>➡️ Push of the Present</h4>
                <p style="font-size: 0.875rem; color: #666;">Trends, strong signals, and drivers</p>
            </div>
            """, unsafe_allow_html=True)
            
            present_content = st.text_area(
                "Current trends and drivers:",
                value=st.session_state.project_data.get('futures_present', ''),
                height=200,
                key="futures_present"
            )
            st.session_state.project_data['futures_present'] = present_content
        
        with col_future:
            st.markdown("""
            <div style="border-top: 4px solid #2ecc71; padding: 1rem; background: white; border-radius: 8px;">
                <h4>🎯 Pull of the Future</h4>
                <p style="font-size: 0.875rem; color: #666;">Images of the future, weak signals, and emerging issues</p>
            </div>
            """, unsafe_allow_html=True)
            
            future_content = st.text_area(
                "Future visions and emerging possibilities:",
                value=st.session_state.project_data.get('futures_future', ''),
                height=200,
                key="futures_future"
            )
            st.session_state.project_data['futures_future'] = future_content
    
    # Navigation
    st.divider()
    col_nav1, col_nav2, col_nav3 = st.columns(3)
    
    with col_nav1:
        if st.button("← Back to Framing"):
            st.session_state.current_phase = 1
            st.rerun()
    
    with col_nav3:
        if st.button("Continue to Futuring →", type="primary"):
            complete_phase(2)
            st.session_state.current_phase = 3
            st.rerun()

# Helper Functions
def complete_phase(phase_num):
    """Mark a phase as completed"""
    if phase_num not in st.session_state.completed_phases:
        st.session_state.completed_phases.append(phase_num)

def validate_phase_1():
    """Validate that Phase 1 requirements are met"""
    return (st.session_state.project_data.get('name') and 
            st.session_state.project_data.get('domain'))

def generate_domain_map():
    """Generate AI domain map content"""
    with st.spinner("🤖 Generating domain map..."):
        import time
        time.sleep(2)  # Simulate AI processing
        
        domain_map_content = """
**Central Domain: Future of Food Security in Lao PDR**

**Sub-domains:**

1. **Agricultural Production & Resources**
   - Climate change impacts and adaptation
   - Sustainable farming practices
   - Crop diversification strategies
   - Water resource management

2. **Technology & Innovation**
   - Digital agriculture platforms
   - Precision farming technologies
   - Agricultural biotechnology
   - Mobile technology adoption

3. **Market Systems & Value Chains**
   - Supply chain infrastructure
   - Export market development
   - Price stabilization mechanisms
   - Regional trade integration

4. **Policy & Governance**
   - Food security strategies
   - Agricultural subsidies
   - Land tenure policies
   - Regulatory frameworks

5. **Human Capital & Knowledge**
   - Farmer education and training
   - Extension services
   - Youth engagement in agriculture
   - Traditional knowledge preservation
        """
        
        st.session_state.generated_content['domain_map'] = domain_map_content
        st.success("✅ Domain map generated successfully!")

def refine_domain_map():
    """Refine existing domain map"""
    with st.spinner("🔧 Refining domain map..."):
        import time
        time.sleep(1)
        
        if 'domain_map' not in st.session_state.generated_content:
            generate_domain_map()
        
        st.success("✅ Domain map refined based on uploaded content!")

def analyze_interviews():
    """Analyze interview data"""
    with st.spinner("📊 Analyzing interview data..."):
        import time
        time.sleep(2)
        
        st.session_state.generated_content['interview_analysis'] = True
        st.success("✅ Interview analysis completed!")

def scan_signals():
    """Scan for signals using AI"""
    with st.spinner("🔍 Scanning for signals..."):
        import time
        time.sleep(2)
        
        st.session_state.generated_content['signals_scan'] = True
        st.success("✅ Signal scanning completed!")

def generate_futures_triangle():
    """Generate futures triangle analysis"""
    with st.spinner("🔺 Generating futures triangle..."):
        import time
        time.sleep(2)
        
        st.session_state.generated_content['futures_triangle'] = True
        st.success("✅ Futures triangle analysis generated!")

def generate_drivers():
    """Generate drivers and uncertainties"""
    with st.spinner("⚡ Analyzing drivers and uncertainties..."):
        import time
        time.sleep(2)
        
        st.session_state.generated_content['drivers'] = True
        st.success("✅ Drivers and uncertainties identified!")

def generate_scenarios():
    """Generate alternative scenarios"""
    with st.spinner("🎯 Creating scenarios..."):
        import time
        time.sleep(2)
        
        st.session_state.generated_content['scenarios'] = True
        st.success("✅ Four alternative scenarios created!")

def generate_impact_analysis():
    """Generate impact analysis"""
    with st.spinner("📊 Analyzing impacts..."):
        import time
        time.sleep(2)
        
        st.session_state.generated_content['impact_analysis'] = True
        st.success("✅ Impact analysis completed!")

def generate_risk_analysis():
    """Generate risk analysis"""
    with st.spinner("⚠️ Analyzing risks..."):
        import time
        time.sleep(2)
        
        st.session_state.generated_content['risk_analysis'] = True
        st.success("✅ Risk analysis completed!")

def generate_policy_recommendations():
    """Generate policy recommendations"""
    with st.spinner("📋 Creating policy recommendations..."):
        import time
        time.sleep(2)
        
        st.session_state.generated_content['policy_recommendations'] = True
        st.success("✅ Policy recommendations generated!")

def generate_ecosystem_plan():
    """Generate ecosystem development plan"""
    with st.spinner("🌐 Creating ecosystem plan..."):
        import time
        time.sleep(2)
        
        st.session_state.generated_content['ecosystem_plan'] = True
        st.success("✅ Foresight ecosystem plan created!")

def export_content(content_type):
    """Export project content"""
    st.success(f"✅ {content_type.title()} export initiated! Download will begin shortly.")

def export_project():
    """Export complete project data"""
    project_summary = {
        'project_name': st.session_state.project_data.get('name', 'Unnamed Project'),
        'domain': st.session_state.project_data.get('domain', 'Not specified'),
        'completed_phases': len(st.session_state.completed_phases),
        'total_phases': 6,
        'generated_content': list(st.session_state.generated_content.keys()),
        'uploaded_files': {k: len(v) if isinstance(v, list) else (1 if v else 0) 
                          for k, v in st.session_state.uploaded_files.items()}
    }
    
    st.json(project_summary)
    st.success("📥 Project data exported!")

def reset_project():
    """Reset all project data"""
    st.session_state.current_phase = 1
    st.session_state.completed_phases = []
    st.session_state.project_data = {}
    st.session_state.uploaded_files = {
        'domain_map': None,
        'interviews': [],
        'signals': [],
        'data': []
    }
    st.session_state.generated_content = {}
    st.success("🗑️ Project reset successfully!")
    st.rerun()

# Run the main application
if __name__ == "__main__":
    main()


    