# import streamlit as st
# import pandas as pd
# from datetime import datetime
# import base64
# import io

# # Page configuration
# st.set_page_config(
#     page_title="DRI Foresight Framework",
#     page_icon="🔮",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Custom CSS to match the original design
# st.markdown("""
# <style>
#     /* Import Google Fonts */
#     @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
#     /* Global Styles */
#     .stApp {
#         font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
#     }
    
#     /* Hide Streamlit branding */
#     #MainMenu {visibility: hidden;}
#     footer {visibility: hidden;}
#     header {visibility: hidden;}
    
#     /* Custom Header */
#     .main-header {
#         background: linear-gradient(135deg, #1a237e 0%, #3f51b5 100%);
#         color: white;
#         padding: 1rem 2rem;
#         margin: -1rem -1rem 2rem -1rem;
#         border-radius: 0 0 10px 10px;
#     }
    
#     .main-header h1 {
#         margin: 0;
#         font-size: 1.5rem;
#         font-weight: 700;
#     }
    
#     /* Sidebar Styling */
#     .css-1d391kg {
#         background-color: #f8f9fa;
#     }
    
#     /* Phase Progress */
#     .phase-progress {
#         background: white;
#         padding: 1rem;
#         border-radius: 8px;
#         margin-bottom: 1rem;
#         box-shadow: 0 2px 4px rgba(0,0,0,0.05);
#     }
    
#     .progress-bar {
#         background: #e0e0e0;
#         height: 8px;
#         border-radius: 4px;
#         overflow: hidden;
#         margin: 0.5rem 0;
#     }
    
#     .progress-fill {
#         background: #4caf50;
#         height: 100%;
#         transition: width 0.3s ease;
#     }
    
#     /* Phase Navigation */
#     .phase-nav {
#         background: white;
#         border-radius: 8px;
#         padding: 1rem;
#         box-shadow: 0 2px 4px rgba(0,0,0,0.05);
#     }
    
#     .phase-item {
#         display: flex;
#         align-items: center;
#         padding: 0.75rem;
#         margin-bottom: 0.5rem;
#         border-radius: 6px;
#         cursor: pointer;
#         transition: all 0.3s;
#         border: 1px solid transparent;
#     }
    
#     .phase-item:hover {
#         background: #f5f7fa;
#     }
    
#     .phase-item.active {
#         background: #e3f2fd;
#         color: #1976d2;
#         border-color: #1976d2;
#     }
    
#     .phase-item.completed {
#         color: #4caf50;
#         background: #e8f5e8;
#     }
    
#     .phase-icon {
#         width: 24px;
#         height: 24px;
#         border-radius: 50%;
#         background: #e0e0e0;
#         display: flex;
#         align-items: center;
#         justify-content: center;
#         font-size: 0.75rem;
#         margin-right: 0.75rem;
#         font-weight: 600;
#     }
    
#     .phase-item.completed .phase-icon {
#         background: #4caf50;
#         color: white;
#     }
    
#     .phase-item.active .phase-icon {
#         background: #1976d2;
#         color: white;
#     }
    
#     /* AI Cards */
#     .ai-card {
#         background: #f5f7fa;
#         border: 1px solid #e0e0e0;
#         border-radius: 8px;
#         padding: 1.5rem;
#         margin: 1rem 0;
#     }
    
#     .ai-header {
#         display: flex;
#         justify-content: space-between;
#         align-items: flex-start;
#         margin-bottom: 1rem;
#     }
    
#     .ai-badge {
#         background: #673ab7;
#         color: white;
#         padding: 0.25rem 0.75rem;
#         border-radius: 20px;
#         font-size: 0.875rem;
#         font-weight: 500;
#     }
    
#     /* Content Cards */
#     .content-card {
#         background: white;
#         border: 1px solid #e0e0e0;
#         border-radius: 8px;
#         padding: 1.5rem;
#         margin: 1rem 0;
#         box-shadow: 0 2px 4px rgba(0,0,0,0.05);
#     }
    
#     .content-card:hover {
#         box-shadow: 0 4px 8px rgba(0,0,0,0.1);
#         transform: translateY(-1px);
#         transition: all 0.3s;
#     }
    
#     /* Signal Cards */
#     .signal-card {
#         background: #f8f9fa;
#         border-left: 4px solid #1976d2;
#         padding: 1rem;
#         margin: 0.5rem 0;
#         border-radius: 4px;
#     }
    
#     .signal-card.strong {
#         border-left-color: #4caf50;
#     }
    
#     .signal-card.weak {
#         border-left-color: #ff9800;
#     }
    
#     /* Scenario Cards */
#     .scenario-card {
#         background: white;
#         border: 2px solid #e0e0e0;
#         border-radius: 8px;
#         padding: 1.5rem;
#         text-align: center;
#         margin: 0.5rem 0;
#         cursor: pointer;
#         transition: all 0.3s;
#     }
    
#     .scenario-card:hover {
#         border-color: #1976d2;
#         transform: scale(1.02);
#     }
    
#     .scenario-card.selected {
#         border-color: #1976d2;
#         background: #e3f2fd;
#     }
    
#     /* Policy Cards */
#     .policy-card {
#         background: #f8f9fa;
#         border: 1px solid #e0e0e0;
#         border-radius: 8px;
#         padding: 1.5rem;
#         margin: 1rem 0;
#     }
    
#     .policy-priority {
#         display: inline-block;
#         padding: 0.25rem 0.75rem;
#         border-radius: 20px;
#         font-size: 0.875rem;
#         font-weight: 500;
#         margin-bottom: 0.5rem;
#     }
    
#     .priority-high {
#         background: #ffebee;
#         color: #c62828;
#     }
    
#     .priority-medium {
#         background: #fff3e0;
#         color: #e65100;
#     }
    
#     .priority-low {
#         background: #e8f5e9;
#         color: #2e7d32;
#     }
    
#     /* Timeline */
#     .timeline-item {
#         display: flex;
#         margin-bottom: 1.5rem;
#         padding: 1rem;
#         background: white;
#         border-radius: 6px;
#         box-shadow: 0 1px 3px rgba(0,0,0,0.1);
#     }
    
#     .timeline-date {
#         min-width: 120px;
#         font-weight: 600;
#         color: #1976d2;
#         margin-right: 1rem;
#     }
    
#     .timeline-content {
#         flex: 1;
#     }
    
#     /* Upload Area */
#     .upload-area {
#         border: 2px dashed #ddd;
#         border-radius: 8px;
#         padding: 2rem;
#         text-align: center;
#         margin: 1rem 0;
#     }
    
#     /* Matrix Grid */
#     .matrix-grid {
#         display: grid;
#         grid-template-columns: repeat(3, 1fr);
#         gap: 0.5rem;
#         margin: 1rem 0;
#     }
    
#     .matrix-cell {
#         border: 1px solid #e0e0e0;
#         border-radius: 6px;
#         padding: 1rem;
#         text-align: center;
#         min-height: 80px;
#         display: flex;
#         align-items: center;
#         justify-content: center;
#         font-size: 0.9rem;
#     }
    
#     .matrix-header {
#         background: #1a237e;
#         color: white;
#         font-weight: bold;
#     }
    
#     /* Success message */
#     .success-message {
#         background: #e8f5e9;
#         color: #2e7d32;
#         padding: 1rem;
#         border-radius: 6px;
#         margin: 1rem 0;
#         border: 1px solid #4caf50;
#     }
    
#     /* Buttons */
#     .stButton > button {
#         border-radius: 6px;
#         border: none;
#         padding: 0.5rem 1rem;
#         font-weight: 500;
#         transition: all 0.3s;
#     }
    
#     .stButton > button[kind="primary"] {
#         background: #1976d2;
#     }
    
#     .stButton > button[kind="secondary"] {
#         background: #f5f7fa;
#         color: #333;
#         border: 1px solid #ddd;
#     }
    
#     /* Metrics */
#     .metric-card {
#         background: white;
#         padding: 1rem;
#         border-radius: 8px;
#         box-shadow: 0 2px 4px rgba(0,0,0,0.05);
#         text-align: center;
#     }
    
#     /* Tabs styling */
#     .stTabs [data-baseweb="tab-list"] {
#         gap: 2px;
#     }
    
#     .stTabs [data-baseweb="tab"] {
#         padding: 0.75rem 1.5rem;
#         border-radius: 6px 6px 0 0;
#     }
# </style>
# """, unsafe_allow_html=True)

# # Initialize session state
# if 'current_phase' not in st.session_state:
#     st.session_state.current_phase = 1
# if 'completed_phases' not in st.session_state:
#     st.session_state.completed_phases = []
# if 'project_data' not in st.session_state:
#     st.session_state.project_data = {}

# # Main Header
# st.markdown("""
# <div class="main-header">
#     <h1>🔮 DRI Foresight Framework</h1>
# </div>
# """, unsafe_allow_html=True)

# # Sidebar
# with st.sidebar:
#     # Progress Indicator
#     progress_percentage = (len(st.session_state.completed_phases) / 6) * 100
#     st.markdown(f"""
#     <div class="phase-progress">
#         <h3>Project Progress</h3>
#         <div class="progress-bar">
#             <div class="progress-fill" style="width: {progress_percentage}%"></div>
#         </div>
#         <p style="margin-top: 0.5rem; font-size: 0.9rem; color: #666;">
#             {int(progress_percentage)}% Complete
#         </p>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Phase Navigation
#     st.markdown('<div class="phase-nav"><h3>Framework Phases</h3>', unsafe_allow_html=True)
    
#     phases = [
#         (1, "Framing", "Define scope and domain"),
#         (2, "Scanning", "Environmental analysis"),
#         (3, "Futuring", "Scenario development"),
#         (4, "Visioning", "Impact analysis"),
#         (5, "Designing", "Policy recommendations"),
#         (6, "Adapting", "Implementation planning")
#     ]
    
#     for phase_num, phase_name, phase_desc in phases:
#         # Determine phase status
#         status_class = ""
#         if phase_num in st.session_state.completed_phases:
#             status_class = "completed"
#         elif phase_num == st.session_state.current_phase:
#             status_class = "active"
            
#         if st.button(f"{phase_num}. {phase_name}", key=f"phase_{phase_num}", help=phase_desc):
#             st.session_state.current_phase = phase_num
#             st.rerun()
    
#     st.markdown('</div>', unsafe_allow_html=True)
    
#     # Export Options
#     st.markdown("---")
#     if st.button("📥 Export Project", type="secondary"):
#         st.success("Export functionality would be implemented here!")

# # Main Content Area
# def render_phase_1():
#     st.header("Phase 1: Framing")
#     st.markdown("*Define the project scope, domain, and establish baseline understanding*")
    
#     col1, col2 = st.columns([2, 1])
    
#     with col1:
#         # Project Setup
#         st.subheader("Project Setup")
#         project_name = st.text_input("Project Name", placeholder="Enter project name")
#         domain_options = [
#             "Choose a domain...",
#             "Food Security & Self-Sufficiency",
#             "Human Capital & TVET", 
#             "SMEs & Fiscal Policy",
#             "Custom Domain"
#         ]
#         selected_domain = st.selectbox("Select Domain Focus", domain_options)
        
#         # Data Upload
#         st.subheader("Upload Baseline Data")
#         uploaded_files = st.file_uploader(
#             "Choose files",
#             type=['pdf', 'csv', 'xlsx', 'xls', 'doc', 'docx'],
#             accept_multiple_files=True,
#             help="Supports PDF, CSV, Excel, and Word documents"
#         )
        
#         if uploaded_files:
#             st.success(f"✅ {len(uploaded_files)} file(s) uploaded successfully")
        
#         # AI Domain Map Generation
#         st.subheader("Domain Map")
#         st.markdown("""
#         <div class="ai-card">
#             <div class="ai-header">
#                 <div>
#                     <h4>AI-Generated Domain Map</h4>
#                     <p style="font-size: 0.9rem; color: #666;">Based on your uploaded data and selected domain</p>
#                 </div>
#                 <span class="ai-badge">AI Assistant</span>
#             </div>
#         </div>
#         """, unsafe_allow_html=True)
        
#         if st.button("🤖 Generate Domain Map", type="primary"):
#             with st.spinner("Generating domain map..."):
#                 import time
#                 time.sleep(2)
#                 st.session_state.domain_map_generated = True
#                 st.success("Domain map generated successfully!")
        
#         if st.session_state.get('domain_map_generated', False):
#             st.markdown("""
#             <div class="content-card">
#                 <h4>Central Domain: Future of Food Security in Lao PDR</h4>
#                 <ul style="margin-top: 1rem;">
#                     <li>Agricultural Production & Resources</li>
#                     <li>Technology & Innovation</li>
#                     <li>Market Systems & Value Chains</li>
#                     <li>Policy & Governance</li>
#                     <li>Environmental & Natural Resource Management</li>
#                 </ul>
#             </div>
#             """, unsafe_allow_html=True)
    
#     with col2:
#         # Stakeholder Interview Questions
#         st.subheader("Interview Questions")
        
#         tab1, tab2 = st.tabs(["Standard", "Custom"])
        
#         with tab1:
#             questions = [
#                 ("Challenge Question", "What do you see as the greatest challenge facing Lao PDR in achieving Vision 2030?"),
#                 ("Opportunity Question", "What is Lao PDR's greatest opportunity towards achieving Vision 2030?"),
#                 ("Success Question", "Imagine it is 2040. Looking back, what has been the greatest success for Lao PDR?")
#             ]
            
#             for title, question in questions:
#                 st.markdown(f"""
#                 <div class="content-card">
#                     <h4>{title}</h4>
#                     <p style="font-size: 0.9rem;">{question}</p>
#                 </div>
#                 """, unsafe_allow_html=True)
        
#         with tab2:
#             custom_question = st.text_area("Add Custom Question")
#             if st.button("Add Question"):
#                 st.success("Question added!")
    
#     # Navigation
#     col1, col2, col3 = st.columns([1, 1, 1])
#     with col2:
#         if st.button("Save Progress", type="secondary"):
#             st.success("Progress saved!")
#     with col3:
#         if st.button("Continue to Scanning →", type="primary"):
#             if 1 not in st.session_state.completed_phases:
#                 st.session_state.completed_phases.append(1)
#             st.session_state.current_phase = 2
#             st.rerun()

# def render_phase_2():
#     st.header("Phase 2: Environmental Scanning")
#     st.markdown("*Identify signals of change and conduct STIRDEEPER analysis*")
    
#     # Horizon Scanning
#     st.subheader("Horizon Scanning")
    
#     tab1, tab2, tab3 = st.tabs(["Strong Signals", "Weak Signals", "AI Suggestions"])
    
#     with tab1:
#         st.markdown("""
#         <div class="signal-card strong">
#             <h4>🟢 Strong Signal: Digital Agriculture Adoption</h4>
#             <p>Increasing use of mobile apps and IoT devices in farming across Southeast Asia</p>
#             <small>Source: Regional Tech Reports, 2024</small>
#         </div>
#         """, unsafe_allow_html=True)
        
#         st.markdown("""
#         <div class="signal-card strong">
#             <h4>🟢 Strong Signal: Climate Impact on Yields</h4>
#             <p>Measurable decrease in rice yields due to changing rainfall patterns</p>
#             <small>Source: Agricultural Ministry Data, 2024</small>
#         </div>
#         """, unsafe_allow_html=True)
    
#     with tab2:
#         st.markdown("""
#         <div class="signal-card weak">
#             <h4>🟡 Weak Signal: Vertical Farming Experiments</h4>
#             <p>Early pilot projects in urban areas showing promising results</p>
#             <small>Source: Innovation Labs, 2025</small>
#         </div>
#         """, unsafe_allow_html=True)
    
#     with tab3:
#         st.markdown("""
#         <div class="ai-card">
#             <div class="ai-header">
#                 <div>
#                     <h4>AI-Powered Signal Detection</h4>
#                     <p style="font-size: 0.9rem; color: #666;">Automatically scan for emerging trends and signals</p>
#                 </div>
#                 <span class="ai-badge">AI Assistant</span>
#             </div>
#         </div>
#         """, unsafe_allow_html=True)
        
#         if st.button("🔍 Scan for Signals", type="primary"):
#             with st.spinner("Scanning for signals..."):
#                 import time
#                 time.sleep(2)
#                 st.success("New signals detected!")
    
#     # STIRDEEPER Analysis
#     st.subheader("STIRDEEPER Analysis")
    
#     stirdeeper_data = {
#         "Social": ["Rural-urban migration trends", "Changing dietary preferences", "Educational access"],
#         "Technological": ["5G rollout progress", "AI in agriculture", "Renewable energy"],
#         "Industry": ["Agricultural modernization", "Processing capabilities", "Export markets"],
#         "Resources": ["Water scarcity concerns", "Soil degradation", "Forest management"],
#         "Demographics": ["Youth population growth", "Aging farmers", "Urban concentration"],
#         "Economics": ["GDP growth projections", "Investment flows", "Trade balances"]
#     }
    
#     col1, col2, col3 = st.columns(3)
    
#     for i, (category, items) in enumerate(stirdeeper_data.items()):
#         with [col1, col2, col3][i % 3]:
#             st.markdown(f"""
#             <div class="content-card">
#                 <h4>{category}</h4>
#                 <ul style="font-size: 0.9rem;">
#                     {"".join([f"<li>{item}</li>" for item in items])}
#                 </ul>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Add Custom Signal
#     st.subheader("Add Custom Signal")
#     col1, col2 = st.columns(2)
#     with col1:
#         signal_title = st.text_input("Signal Title")
#     with col2:
#         signal_strength = st.selectbox("Signal Strength", ["Weak", "Strong"])
    
#     signal_desc = st.text_area("Description")
    
#     if st.button("Add Signal"):
#         st.success("Signal added successfully!")
    
#     # Navigation
#     col1, col2, col3 = st.columns([1, 1, 1])
#     with col1:
#         if st.button("← Back to Framing"):
#             st.session_state.current_phase = 1
#             st.rerun()
#     with col2:
#         if st.button("Save Progress", type="secondary"):
#             st.success("Progress saved!")
#     with col3:
#         if st.button("Continue to Futuring →", type="primary"):
#             if 2 not in st.session_state.completed_phases:
#                 st.session_state.completed_phases.append(2)
#             st.session_state.current_phase = 3
#             st.rerun()

# def render_phase_3():
#     st.header("Phase 3: Futuring")
#     st.markdown("*Develop drivers, uncertainties, and alternative scenarios*")
    
#     # Drivers and Uncertainties
#     st.subheader("Key Drivers & Uncertainties")
    
#     st.markdown("""
#     <div class="ai-card">
#         <div class="ai-header">
#             <div>
#                 <h4>AI-Generated Drivers Analysis</h4>
#                 <p style="font-size: 0.9rem; color: #666;">Identify key forces shaping the future</p>
#             </div>
#             <span class="ai-badge">AI Assistant</span>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     if st.button("⚡ Generate Drivers & Uncertainties", type="primary"):
#         with st.spinner("Analyzing drivers and uncertainties..."):
#             import time
#             time.sleep(2)
#             st.session_state.drivers_generated = True
#             st.success("Drivers analysis completed!")
    
#     if st.session_state.get('drivers_generated', False):
#         col1, col2, col3 = st.columns(3)
        
#         with col1:
#             st.markdown("""
#             <div class="content-card">
#                 <h4>🔄 Key Driver: Climate Change</h4>
#                 <p>Increasing temperatures and changing precipitation patterns affecting agricultural productivity</p>
#             </div>
#             """, unsafe_allow_html=True)
        
#         with col2:
#             st.markdown("""
#             <div class="content-card">
#                 <h4>❓ Critical Uncertainty: Technology Adoption</h4>
#                 <p>Rate and extent of digital technology adoption in rural farming communities</p>
#             </div>
#             """, unsafe_allow_html=True)
        
#         with col3:
#             st.markdown("""
#             <div class="content-card">
#                 <h4>🔄 Key Driver: Market Integration</h4>
#                 <p>ASEAN economic integration and trade agreements opening new markets</p>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Scenario Development
#     st.subheader("Alternative Futures Scenarios")
    
#     col1, col2 = st.columns(2)
#     with col1:
#         uncertainty1 = st.selectbox("Uncertainty 1 (X-axis)", 
#                                    ["Technology Adoption Rate", "Climate Impact Severity", "Economic Integration Level"])
#     with col2:
#         uncertainty2 = st.selectbox("Uncertainty 2 (Y-axis)", 
#                                    ["Government Policy Support", "International Cooperation", "Resource Availability"])
    
#     if st.button("🎯 Generate Scenarios", type="primary"):
#         with st.spinner("Generating scenarios..."):
#             import time
#             time.sleep(2)
#             st.session_state.scenarios_generated = True
#             st.success("Scenarios generated!")
    
#     if st.session_state.get('scenarios_generated', False):
#         st.markdown("### Scenario Matrix")
#         col1, col2 = st.columns(2)
        
#         with col1:
#             st.markdown("""
#             <div class="scenario-card">
#                 <h4>Digital Harvest</h4>
#                 <p>High tech adoption + Strong policy support</p>
#             </div>
#             """, unsafe_allow_html=True)
            
#             st.markdown("""
#             <div class="scenario-card">
#                 <h4>Traditional Resilience</h4>
#                 <p>Low tech adoption + Strong policy support</p>
#             </div>
#             """, unsafe_allow_html=True)
        
#         with col2:
#             st.markdown("""
#             <div class="scenario-card">
#                 <h4>Market Innovation</h4>
#                 <p>High tech adoption + Weak policy support</p>
#             </div>
#             """, unsafe_allow_html=True)
            
#             st.markdown("""
#             <div class="scenario-card">
#                 <h4>Subsistence Struggle</h4>
#                 <p>Low tech adoption + Weak policy support</p>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Futures Triangle
#     st.subheader("Futures Triangle Analysis")
    
#     col1, col2, col3 = st.columns(3)
    
#     with col1:
#         st.markdown("""
#         <div class="content-card">
#             <h4>🏋️ Weight of the Past</h4>
#             <ul style="margin-top: 0.5rem; font-size: 0.9rem;">
#                 <li>Traditional farming practices</li>
#                 <li>Limited infrastructure</li>
#                 <li>Historical trade patterns</li>
#             </ul>
#         </div>
#         """, unsafe_allow_html=True)
    
#     with col2:
#         st.markdown("""
#         <div class="content-card">
#             <h4>🚀 Push of the Present</h4>
#             <ul style="margin-top: 0.5rem; font-size: 0.9rem;">
#                 <li>Climate change urgency</li>
#                 <li>ASEAN integration</li>
#                 <li>Youth modernization</li>
#             </ul>
#         </div>
#         """, unsafe_allow_html=True)
    
#     with col3:
#         st.markdown("""
#         <div class="content-card">
#             <h4>🎯 Pull of the Future</h4>
#             <ul style="margin-top: 0.5rem; font-size: 0.9rem;">
#                 <li>Vision 2030 goals</li>
#                 <li>Sustainable development</li>
#                 <li>Food security targets</li>
#             </ul>
#         </div>
#         """, unsafe_allow_html=True)
    
#     # Navigation
#     col1, col2, col3 = st.columns([1, 1, 1])
#     with col1:
#         if st.button("← Back to Scanning"):
#             st.session_state.current_phase = 2
#             st.rerun()
#     with col2:
#         if st.button("Save Progress", type="secondary"):
#             st.success("Progress saved!")
#     with col3:
#         if st.button("Continue to Visioning →", type="primary"):
#             if 3 not in st.session_state.completed_phases:
#                 st.session_state.completed_phases.append(3)
#             st.session_state.current_phase = 4
#             st.rerun()

# def render_phase_4():
#     st.header("Phase 4: Visioning")
#     st.markdown("*Explore impacts and implications of scenarios*")
    
#     # Scenario Selection
#     st.subheader("Select Scenario for Analysis")
    
#     scenarios = [
#         ("Digital Harvest", "Analyze impacts of high-tech agricultural transformation"),
#         ("Traditional Resilience", "Explore sustainable traditional practices"),
#         ("Market Innovation", "Examine private sector-led development"),
#         ("Subsistence Struggle", "Understand risk mitigation needs")
#     ]
    
#     selected_scenario = st.radio(
#         "Choose scenario:",
#         scenarios,
#         format_func=lambda x: f"{x[0]} - {x[1]}"
#     )
    
#     # Impact Analysis
#     st.subheader(f"Impact Analysis: {selected_scenario[0]} Scenario")
    
#     st.markdown("""
#     <div class="ai-card">
#         <div class="ai-header">
#             <div>
#                 <h4>AI-Generated Impact Assessment</h4>
#                 <p style="font-size: 0.9rem; color: #666;">Analyze near-term and long-term implications</p>
#             </div>
#             <span class="ai-badge">AI Assistant</span>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     if st.button("📊 Generate Impact Analysis", type="primary"):
#         with st.spinner("Analyzing scenario impacts..."):
#             import time
#             time.sleep(2)
#             st.session_state.impacts_generated = True
#             st.success("Impact analysis completed!")
    
#     if st.session_state.get('impacts_generated', False):
#         st.markdown("### Timeline of Impacts")
        
#         timeline_data = [
#             ("2025-2027", "Near-term Impacts", [
#                 "Initial technology investment costs",
#                 "Digital literacy training needs", 
#                 "Early adopter advantages"
#             ]),
#             ("2028-2032", "Mid-term Implications", [
#                 "Productivity gains materialization",
#                 "Market structure transformation",
#                 "Rural employment shifts"
#             ]),
#             ("2033-2040", "Long-term Transformations", [
#                 "Food system resilience achieved",
#                 "Export competitiveness established", 
#                 "Sustainable practices normalized"
#             ])
#         ]
        
#         for period, title, impacts in timeline_data:
#             st.markdown(f"""
#             <div class="timeline-item">
#                 <div class="timeline-date">{period}</div>
#                 <div class="timeline-content">
#                     <h4>{title}</h4>
#                     <ul>
#                         {"".join([f"<li>{impact}</li>" for impact in impacts])}
#                     </ul>
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Stakeholder Implications
#     st.subheader("Stakeholder Implications")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.markdown("""
#         <div class="content-card">
#             <h4>👨‍🌾 Farmers</h4>
#             <p>Need for reskilling, access to credit for technology, potential income increases</p>
#         </div>
#         """, unsafe_allow_html=True)
        
#         st.markdown("""
#         <div class="content-card">
#             <h4>🏛️ Government</h4>
#             <p>Infrastructure investment requirements, policy framework updates, subsidy restructuring</p>
#         </div>
#         """, unsafe_allow_html=True)
    
#     with col2:
#         st.markdown("""
#         <div class="content-card">
#             <h4>🏪 Private Sector</h4>
#             <p>New market opportunities, supply chain modernization, investment potential</p>
#         </div>
#         """, unsafe_allow_html=True)
        
#         st.markdown("""
#         <div class="content-card">
#             <h4>🌍 International Partners</h4>
#             <p>Technology transfer programs, capacity building support, trade facilitation</p>
#         </div>
#         """, unsafe_allow_html=True)
    
#     # Navigation
#     col1, col2, col3 = st.columns([1, 1, 1])
#     with col1:
#         if st.button("← Back to Futuring"):
#             st.session_state.current_phase = 3
#             st.rerun()
#     with col2:
#         if st.button("Save Progress", type="secondary"):
#             st.success("Progress saved!")
#     with col3:
#         if st.button("Continue to Designing →", type="primary"):
#             if 4 not in st.session_state.completed_phases:
#                 st.session_state.completed_phases.append(4)
#             st.session_state.current_phase = 5
#             st.rerun()

# def render_phase_5():
#     st.header("Phase 5: Designing")
#     st.markdown("*Analyze risks, resources, and develop policy recommendations*")
    
#     # Risk Analysis
#     st.subheader("Risk Assessment")
    
#     st.markdown("""
#     <div class="ai-card">
#         <div class="ai-header">
#             <div>
#                 <h4>AI-Powered Risk Analysis</h4>
#                 <p style="font-size: 0.9rem; color: #666;">Identify and evaluate potential risks across scenarios</p>
#             </div>
#             <span class="ai-badge">AI Assistant</span>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     if st.button("⚠️ Generate Risk Analysis", type="primary"):
#         with st.spinner("Analyzing risks..."):
#             import time
#             time.sleep(2)
#             st.session_state.risks_generated = True
#             st.success("Risk analysis completed!")
    
#     if st.session_state.get('risks_generated', False):
#         risk_data = [
#             ("High Risk", "priority-high", "Technology Adoption Barriers", 
#              "Limited digital literacy and infrastructure in rural areas could prevent equitable access to agricultural technologies.",
#              "Comprehensive training programs and phased technology rollout"),
#             ("Medium Risk", "priority-medium", "Climate Volatility",
#              "Unpredictable weather patterns may disrupt traditional and modern farming practices.",
#              "Diversification strategies and climate-resilient crop varieties"),
#             ("Low Risk", "priority-low", "Market Competition",
#              "Increased regional competition as neighboring countries also modernize agriculture.",
#              "Focus on unique value propositions and quality standards")
#         ]
        
#         for priority, priority_class, title, description, mitigation in risk_data:
#             st.markdown(f"""
#             <div class="policy-card">
#                 <span class="policy-priority {priority_class}">{priority}</span>
#                 <h4>{title}</h4>
#                 <p>{description}</p>
#                 <p><strong>Mitigation:</strong> {mitigation}</p>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Resource Requirements
#     st.subheader("Resource Analysis")
    
#     st.markdown("**Resource Requirements Matrix**")
    
#     resource_data = {
#         "Financial": ["$500M technology fund", "Subsidy restructuring", "PPP investments"],
#         "Human Capital": ["10,000 extension workers", "Digital literacy trainers", "Technical specialists"],
#         "Infrastructure": ["Rural broadband", "Storage facilities", "Transport networks"],
#         "Institutional": ["Policy frameworks", "Regulatory updates", "Coordination bodies"],
#         "Natural Resources": ["Water management", "Soil conservation", "Biodiversity protection"],
#         "Technology": ["IoT sensors", "Data platforms", "Mobile applications"]
#     }
    
#     col1, col2, col3 = st.columns(3)
    
#     for i, (category, items) in enumerate(resource_data.items()):
#         with [col1, col2, col3][i % 3]:
#             st.markdown(f"""
#             <div class="content-card">
#                 <h4 style="background: #1a237e; color: white; padding: 0.5rem; margin: -1.5rem -1.5rem 1rem -1.5rem; text-align: center;">{category}</h4>
#                 <ul style="font-size: 0.9rem;">
#                     {"".join([f"<li>{item}</li>" for item in items])}
#                 </ul>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Policy Recommendations
#     st.subheader("Policy Recommendations")
    
#     st.markdown("""
#     <div class="ai-card">
#         <div class="ai-header">
#             <div>
#                 <h4>AI-Generated Policy Options</h4>
#                 <p style="font-size: 0.9rem; color: #666;">Strategic recommendations based on scenario analysis</p>
#             </div>
#             <span class="ai-badge">AI Assistant</span>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     if st.button("📋 Generate Policy Recommendations", type="primary"):
#         with st.spinner("Generating policy recommendations..."):
#             import time
#             time.sleep(2)
#             st.session_state.policies_generated = True
#             st.success("Policy recommendations generated!")
    
#     if st.session_state.get('policies_generated', False):
#         policy_data = [
#             ("Priority 1", "priority-high", "National Digital Agriculture Strategy",
#              "Develop comprehensive framework for agricultural digitalization including:",
#              ["Technology adoption incentives", "Public-private partnerships", "Rural connectivity targets"],
#              "Q3 2025 - Q2 2026", "Ministry of Agriculture"),
#             ("Priority 2", "priority-high", "Farmer Capacity Building Program",
#              "Launch nationwide training initiative covering:",
#              ["Digital literacy basics", "Precision agriculture techniques", "Market access platforms"],
#              "Q1 2026 - Q4 2027", "Ministry of Education & Agriculture")
#         ]
        
#         for priority, priority_class, title, description, items, timeline, lead_agency in policy_data:
#             st.markdown(f"""
#             <div class="policy-card">
#                 <span class="policy-priority {priority_class}">{priority}</span>
#                 <h4>{title}</h4>
#                 <p>{description}</p>
#                 <ul style="margin-top: 0.5rem;">
#                     {"".join([f"<li>{item}</li>" for item in items])}
#                 </ul>
#                 <p><strong>Timeline:</strong> {timeline}</p>
#                 <p><strong>Lead Agency:</strong> {lead_agency}</p>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Navigation
#     col1, col2, col3 = st.columns([1, 1, 1])
#     with col1:
#         if st.button("← Back to Visioning"):
#             st.session_state.current_phase = 4
#             st.rerun()
#     with col2:
#         if st.button("Save Progress", type="secondary"):
#             st.success("Progress saved!")
#     with col3:
#         if st.button("Continue to Adapting →", type="primary"):
#             if 5 not in st.session_state.completed_phases:
#                 st.session_state.completed_phases.append(5)
#             st.session_state.current_phase = 6
#             st.rerun()

# def render_phase_6():
#     st.header("Phase 6: Adapting")
#     st.markdown("*Communicate outcomes and build foresight ecosystem*")
    
#     # Communication Strategy
#     st.subheader("Communication Strategy")
    
#     col1, col2, col3 = st.columns(3)
    
#     with col1:
#         st.markdown("""
#         <div class="content-card">
#             <h4>📊 Executive Summary</h4>
#             <p>2-page brief for senior leadership highlighting key findings and urgent actions</p>
#         </div>
#         """, unsafe_allow_html=True)
#         if st.button("Generate Summary", key="gen_summary"):
#             st.success("Executive summary generated!")
    
#     with col2:
#         st.markdown("""
#         <div class="content-card">
#             <h4>📑 Full Report</h4>
#             <p>Comprehensive documentation of methodology, findings, and recommendations</p>
#         </div>
#         """, unsafe_allow_html=True)
#         if st.button("Generate Report", key="gen_report"):
#             st.success("Full report generated!")
    
#     with col3:
#         st.markdown("""
#         <div class="content-card">
#             <h4>🎯 Action Plan</h4>
#             <p>Implementation roadmap with timelines, responsibilities, and milestones</p>
#         </div>
#         """, unsafe_allow_html=True)
#         if st.button("Generate Plan", key="gen_plan"):
#             st.success("Action plan generated!")
    
#     # Stakeholder Engagement Plan
#     st.subheader("Stakeholder Engagement Plan")
    
#     engagement_timeline = [
#         ("Week 1", "High-Level Briefing", "Present findings to steering committee and senior government officials"),
#         ("Week 2-3", "Sector Workshops", "Detailed sessions with agriculture, technology, and finance sectors"),
#         ("Week 4", "Public Forum", "Open dialogue with civil society and farmer organizations")
#     ]
    
#     for week, title, description in engagement_timeline:
#         st.markdown(f"""
#         <div class="timeline-item">
#             <div class="timeline-date">{week}</div>
#             <div class="timeline-content">
#                 <h4>{title}</h4>
#                 <p>{description}</p>
#             </div>
#         </div>
#         """, unsafe_allow_html=True)
    
#     # Foresight Ecosystem
#     st.subheader("Building Foresight Ecosystem")
    
#     st.markdown("""
#     <div class="ai-card">
#         <div class="ai-header">
#             <div>
#                 <h4>Ecosystem Development Plan</h4>
#                 <p style="font-size: 0.9rem; color: #666;">Establish sustainable foresight capabilities</p>
#             </div>
#             <span class="ai-badge">AI Assistant</span>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     if st.button("🌐 Generate Ecosystem Plan", type="primary"):
#         with st.spinner("Generating ecosystem plan..."):
#             import time
#             time.sleep(2)
#             st.session_state.ecosystem_generated = True
#             st.success("Ecosystem plan generated!")
    
#     if st.session_state.get('ecosystem_generated', False):
#         col1, col2, col3 = st.columns(3)
        
#         with col1:
#             st.markdown("""
#             <div class="content-card">
#                 <h4>🏛️ Institutional Framework</h4>
#                 <ul style="font-size: 0.9rem; margin-top: 0.5rem;">
#                     <li>National Foresight Unit establishment</li>
#                     <li>Cross-ministry coordination mechanism</li>
#                     <li>Annual foresight review process</li>
#                 </ul>
#             </div>
#             """, unsafe_allow_html=True)
        
#         with col2:
#             st.markdown("""
#             <div class="content-card">
#                 <h4>🎓 Capacity Building</h4>
#                 <ul style="font-size: 0.9rem; margin-top: 0.5rem;">
#                     <li>Foresight training programs</li>
#                     <li>International partnerships</li>
#                     <li>Knowledge sharing platforms</li>
#                 </ul>
#             </div>
#             """, unsafe_allow_html=True)
        
#         with col3:
#             st.markdown("""
#             <div class="content-card">
#                 <h4>🔄 Continuous Monitoring</h4>
#                 <ul style="font-size: 0.9rem; margin-top: 0.5rem;">
#                     <li>Signal tracking system</li>
#                     <li>Quarterly trend updates</li>
#                     <li>Scenario review cycles</li>
#                 </ul>
#             </div>
#             """, unsafe_allow_html=True)
    
#     # Export Options
#     st.subheader("Export Project Outputs")
    
#     col1, col2, col3 = st.columns(3)
    
#     with col1:
#         st.markdown("""
#         <div class="content-card">
#             <h4>📄 PDF Report</h4>
#             <p>Professional formatted report with all findings</p>
#         </div>
#         """, unsafe_allow_html=True)
#         if st.button("Export PDF", key="export_pdf", type="secondary"):
#             # Simulate PDF export
#             with st.spinner("Generating PDF..."):
#                 import time
#                 time.sleep(2)
            
#             # Create download button for simulated PDF
#             pdf_data = "Sample PDF content would be here..."
#             st.download_button(
#                 label="📥 Download PDF",
#                 data=pdf_data,
#                 file_name="DRI_Foresight_Report.pdf",
#                 mime="application/pdf"
#             )
    
#     with col2:
#         st.markdown("""
#         <div class="content-card">
#             <h4>📊 Data Package</h4>
#             <p>Raw data, analysis files, and visualizations</p>
#         </div>
#         """, unsafe_allow_html=True)
#         if st.button("Export Data", key="export_data", type="secondary"):
#             # Create sample data
#             sample_data = pd.DataFrame({
#                 'Phase': ['Framing', 'Scanning', 'Futuring', 'Visioning', 'Designing', 'Adapting'],
#                 'Status': ['Completed', 'Completed', 'Completed', 'Completed', 'Completed', 'In Progress'],
#                 'Key Outputs': ['Domain Map', 'Signals & Trends', 'Scenarios', 'Impact Analysis', 'Policy Recommendations', 'Implementation Plan']
#             })
            
#             csv_data = sample_data.to_csv(index=False)
#             st.download_button(
#                 label="📥 Download Data",
#                 data=csv_data,
#                 file_name="DRI_Project_Data.csv",
#                 mime="text/csv"
#             )
    
#     with col3:
#         st.markdown("""
#         <div class="content-card">
#             <h4>🎥 Presentation</h4>
#             <p>Slide deck for stakeholder presentations</p>
#         </div>
#         """, unsafe_allow_html=True)
#         if st.button("Export Slides", key="export_slides", type="secondary"):
#             st.success("Presentation slides would be generated here!")
    
#     # Final Navigation
#     col1, col2, col3 = st.columns([1, 1, 1])
#     with col1:
#         if st.button("← Back to Designing"):
#             st.session_state.current_phase = 5
#             st.rerun()
#     with col2:
#         if st.button("Save Project", type="secondary"):
#             st.success("Project saved successfully!")
#     with col3:
#         if st.button("Complete Project ✓", type="primary"):
#             if 6 not in st.session_state.completed_phases:
#                 st.session_state.completed_phases.append(6)
#             st.balloons()
#             st.success("🎉 Congratulations! Your DRI Foresight Framework project is complete!")

# # Main content routing
# def main():
#     phase_functions = {
#         1: render_phase_1,
#         2: render_phase_2,
#         3: render_phase_3,
#         4: render_phase_4,
#         5: render_phase_5,
#         6: render_phase_6
#     }
    
#     # Render the current phase
#     if st.session_state.current_phase in phase_functions:
#         phase_functions[st.session_state.current_phase]()
#     else:
#         st.error("Invalid phase selected")

# # Run the main function
# if __name__ == "__main__":
#     main()




















