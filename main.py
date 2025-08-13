# # backend.py
#GLM Code

# from dotenv import load_dotenv
# from groq import Groq
# import json
# import os
# import tempfile
# import re
# import time
# import base64
# import io
# import pandas as pd
# import numpy as np
# from collections import Counter
# import nltk
# from nltk.corpus import stopwords
# from nltk.tokenize import word_tokenize, sent_tokenize
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity
# from PyPDF2 import PdfReader
# from docx import Document

# # Download NLTK resources (only needed once)
# try:
#     nltk.data.find('tokenizers/punkt')
# except LookupError:
#     nltk.download('punkt')
    
# try:
#     nltk.data.find('corpora/stopwords')
# except LookupError:
#     nltk.download('stopwords')

# class DRI_Backend:
#     def __init__(self):
#         # Load environment variables
#         load_dotenv()
        
#         # Initialize Groq client
#         self.groq_api_key = os.getenv("GROQ_API_KEY")
#         self.client = Groq(api_key=self.groq_api_key)
        
#         # Rest of the initialization remains the same
#         self.session_state = {
#             'current_phase': 1,
#             'completed_phases': [],
#             'project_data': {},
#             'uploaded_files': [],
#             'selected_domain': "",
#             'custom_domain': "",
#             'domain_map_generated': False,
#             'extracted_signals': {'strong': [], 'weak': []},
#             'custom_signals': [],
#             'interview_questions': {
#                 'challenge': "What do you see as the greatest challenge facing Lao PDR in achieving Vision 2030?",
#                 'opportunity': "What is Lao PDR's greatest opportunity towards achieving Vision 2030?",
#                 'success': "Imagine it is 2040. Looking back, what has been the greatest success for Lao PDR?",
#                 'custom': []
#             }
#         }
    
        
#         # Domain-specific templates
#         self.domain_templates = {
#             "Food Security & Self-Sufficiency": {
#                 "title": "Future of Food Security in Lao PDR",
#                 "components": [
#                     "Agricultural Production & Resources",
#                     "Technology & Innovation",
#                     "Market Systems & Value Chains",
#                     "Policy & Governance",
#                     "Environmental & Natural Resource Management"
#                 ],
#                 "stirdeeper": {
#                     "Social": ["Rural-urban migration trends", "Changing dietary preferences", "Nutritional education"],
#                     "Technological": ["Precision agriculture", "AI in farming", "Supply chain tech"],
#                     "Industry": ["Agricultural modernization", "Food processing", "Export markets"],
#                     "Resources": ["Water scarcity", "Soil health", "Land availability"],
#                     "Demographics": ["Aging farmers", "Youth migration", "Population growth"],
#                     "Economics": ["Food price volatility", "Subsidies", "Trade policies"]
#                 }
#             },
#             "Human Capital & TVET": {
#                 "title": "Future of Human Capital & TVET in Lao PDR",
#                 "components": [
#                     "Education Systems",
#                     "Skills Development",
#                     "Labor Market Dynamics",
#                     "Industry Partnerships",
#                     "Policy & Regulation"
#                 ],
#                 "stirdeeper": {
#                     "Social": ["Educational inequality", "Cultural attitudes to skills", "Social mobility"],
#                     "Technological": ["EdTech adoption", "Online learning", "Digital skills training"],
#                     "Industry": ["Labor market demands", "Industry-academia gaps", "Apprenticeships"],
#                     "Resources": ["Educational funding", "Teacher quality", "Learning infrastructure"],
#                     "Demographics": ["Youth unemployment", "Aging workforce", "Skill mismatches"],
#                     "Economics": ["ROI on education", "Wage trends", "Productivity metrics"]
#                 }
#             },
#             "SMEs & Fiscal Policy": {
#                 "title": "Future of SMEs & Fiscal Policy in Lao PDR",
#                 "components": [
#                     "Business Environment",
#                     "Access to Finance",
#                     "Market Opportunities",
#                     "Fiscal Incentives",
#                     "Regulatory Framework"
#                 ],
#                 "stirdeeper": {
#                     "Social": ["Entrepreneurial culture", "Business networks", "Community support"],
#                     "Technological": ["Digital transformation", "E-commerce", "Business automation"],
#                     "Industry": ["Supply chain resilience", "Market access", "Competitive landscape"],
#                     "Resources": ["Access to finance", "Skilled labor", "Raw materials"],
#                     "Demographics": ["Age of entrepreneurs", "Gender diversity", "Regional distribution"],
#                     "Economics": ["Tax policies", "Interest rates", "Fiscal incentives"]
#                 }
#             }
#         }

#     def call_groq_api(self, prompt, model="meta-llama/llama-4-scout-17b-16e-instruct"):
#         """Call the Groq API with the given prompt and model."""
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "user",
#                         "content": prompt,
#                     }
#                 ],
#                 model=model,
#                 temperature=0.3,  # Lower temperature for more focused responses
#                 max_tokens=1000,
#             )
#             response = chat_completion.choices[0].message.content
#             print(f"Groq API response: {response}")  # For debugging
#             return response
#         except Exception as e:
#             print(f"Error calling Groq API: {e}")
#             return None
    
#     def extract_text_from_documents(self, uploaded_files):
#         """Extract text content from various document types"""
#         all_text = ""
        
#         for file in uploaded_files:
#             # Get file extension
#             file_extension = os.path.splitext(file.name)[1].lower()
            
#             # Create a temporary file
#             with tempfile.NamedTemporaryFile(delete=False, suffix=file_extension) as temp_file:
#                 temp_file.write(file.getvalue())
#                 temp_file_path = temp_file.name
            
#             try:
#                 # Process based on file type
#                 if file_extension == '.pdf':
#                     # Extract text from PDF
#                     pdf_reader = PdfReader(temp_file_path)
#                     for page in pdf_reader.pages:
#                         all_text += page.extract_text() + "\n"
                        
#                 elif file_extension == '.docx':
#                     # Extract text from Word document
#                     doc = Document(temp_file_path)
#                     for paragraph in doc.paragraphs:
#                         all_text += paragraph.text + "\n"
                        
#                 elif file_extension in ['.csv', '.xlsx', '.xls']:
#                     # Extract text from Excel/CSV files
#                     if file_extension == '.csv':
#                         df = pd.read_csv(temp_file_path)
#                     else:
#                         df = pd.read_excel(temp_file_path)
                    
#                     # Convert all columns to string and concatenate
#                     for col in df.columns:
#                         all_text += ' '.join(df[col].astype(str)) + "\n"
                        
#                 elif file_extension in ['.txt']:
#                     # Extract text from plain text files
#                     with open(temp_file_path, 'r', encoding='utf-8', errors='ignore') as f:
#                         all_text += f.read() + "\n"
                        
#             except Exception as e:
#                 print(f"Error processing {file.name}: {str(e)}")
                
#             finally:
#                 # Clean up temporary file
#                 os.unlink(temp_file_path)
        
#         return all_text
    
#     def preprocess_text(self, text):
#         """Clean and preprocess text for analysis"""
#         # Convert to lowercase
#         text = text.lower()
        
#         # Remove special characters and numbers
#         text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        
#         # Remove extra whitespace
#         text = re.sub(r'\s+', ' ', text).strip()
        
#         # Tokenize
#         tokens = word_tokenize(text)
        
#         # Remove stopwords
#         stop_words = set(stopwords.words('english'))
#         filtered_tokens = [word for word in tokens if word not in stop_words and len(word) > 2]
        
#         # Join tokens back into text
#         processed_text = ' '.join(filtered_tokens)
        
#         return processed_text
    
#     def extract_signals(self, text, domain_focus, min_frequency=3):
#         """Extract strong and weak signals from text based on domain focus using Groq API."""
#         # If no text is provided, return empty lists
#         if not text or len(text.strip()) < 100:
#             return [], []
        
#         # Create a prompt for the Groq API
#         prompt = f"""
#         You are an expert in cricket development in Laos. Your task is to extract and classify signals from the provided text.
#         The domain is: {domain_focus}.

#         Instructions:
#         1. Extract up to 5 strong signals and 5 weak signals from the text.
#         2. Strong signals are well-established trends with clear evidence and high certainty.
#         3. Weak signals are early indicators that are emerging and uncertain.
#         4. For each signal, provide the exact sentence from the text that contains the signal.

#         Format your response as a JSON object with the following structure:
#         {{
#             "strong_signals": [
#                 "Sentence 1",
#                 "Sentence 2",
#                 ...
#             ],
#             "weak_signals": [
#                 "Sentence 1",
#                 "Sentence 2",
#                 ...
#             ]
#         }}

#         Only return the JSON object, nothing else.

#         Text:
#         {text[:4000]}  # Limit text to avoid token limits
#         """

#         # Call the Groq API
#         response = self.call_groq_api(prompt)
#         print(f"Groq API response: {response}")  # For debugging
        
#         if response:
#             try:
#                 signals = json.loads(response)
#                 return signals.get('strong_signals', []), signals.get('weak_signals', [])
#             except (json.JSONDecodeError, KeyError) as e:
#                 print(f"Error parsing signals response: {e}")
#                 # If JSON parsing fails, return empty lists
#                 return [], []
#         else:
#             # Fallback if API call fails
#             return [], []
        
#     def generate_domain_map(self, domain_focus):
#         """Generate a domain map based on the selected domain using Groq API and uploaded documents."""
#         # If custom domain, use the custom domain name
#         if domain_focus == "Custom Domain":
#             custom_domain = self.session_state.get('custom_domain', "Custom Domain")
#             domain_name = custom_domain
#         else:
#             domain_name = domain_focus

#         # Extract text from uploaded documents if available
#         uploaded_files = self.session_state.get('uploaded_files', [])
#         document_text = ""
#         if uploaded_files:
#             document_text = self.extract_text_from_documents(uploaded_files)
#             # Limit text length to avoid token limits
#             document_text = document_text[:4000]  # First 4000 characters

#         # Create a prompt for the Groq API
#         prompt = f"""
#         You are an expert in strategic foresight and domain analysis. Based on the provided document about cricket in Laos, 
#         generate a domain map with 5 key components that are most relevant to cricket development in Lao PDR.
        
#         Document content:
#         {document_text}
        
#         Format your response as a JSON object with the following structure:
#         {{
#             "title": "Future of Cricket in Lao PDR",
#             "components": [
#                 "Component 1",
#                 "Component 2", 
#                 "Component 3",
#                 "Component 4",
#                 "Component 5"
#             ]
#         }}
        
#         Each component should be a concise phrase (3-5 words) that represents a critical aspect of cricket development in Laos.
#         Only return the JSON object, nothing else.
#         """

#         # Call the Groq API
#         response = self.call_groq_api(prompt)
#         if response:
#             try:
#                 # Parse the JSON response
#                 domain_map = json.loads(response)
#                 return domain_map
#             except json.JSONDecodeError:
#                 # If JSON parsing fails, try to extract components manually
#                 print(f"Failed to parse JSON: {response}")
#                 # Fallback to manual extraction if needed
#                 return {
#                     "title": "Future of Cricket in Lao PDR",
#                     "components": [
#                         "Infrastructure Development",
#                         "Youth Participation Programs",
#                         "International Partnerships",
#                         "Women's Cricket Development",
#                         "Sustainable Funding Models"
#                     ]
#                 }
#         else:
#             # Fallback if API call fails
#             return {
#                 "title": "Future of Cricket in Lao PDR",
#                 "components": [
#                     "Infrastructure Development",
#                     "Youth Participation Programs", 
#                     "International Partnerships",
#                     "Women's Cricket Development",
#                     "Sustainable Funding Models"
#                 ]
#             }
    
#     def get_stirdeeper_analysis(self, domain_focus):
#         """Get STIRDEEPER analysis based on the selected domain using Groq API."""
#         # If custom domain, use the custom domain name
#         if domain_focus == "Custom Domain":
#             custom_domain = self.session_state.get('custom_domain', "Custom Domain")
#             domain_name = custom_domain
#         else:
#             domain_name = domain_focus

#         # Create a prompt for the Groq API
#         prompt = f"""
#         Generate a STIRDEEPER analysis for the domain: {domain_name} in the context of Lao PDR.
#         STIRDEEPER stands for: Social, Technological, Industry, Resources, Demographics, Environmental, Economics, Ethical, Regulatory.
#         For each of these dimensions, provide 3 key trends or factors relevant to {domain_name}.

#         Format your response as a JSON object with the following structure:
#         {{
#             "Social": ["Trend 1", "Trend 2", "Trend 3"],
#             "Technological": ["Trend 1", "Trend 2", "Trend 3"],
#             "Industry": ["Trend 1", "Trend 2", "Trend 3"],
#             "Resources": ["Trend 1", "Trend 2", "Trend 3"],
#             "Demographics": ["Trend 1", "Trend 2", "Trend 3"],
#             "Environmental": ["Trend 1", "Trend 2", "Trend 3"],
#             "Economics": ["Trend 1", "Trend 2", "Trend 3"],
#             "Ethical": ["Trend 1", "Trend 2", "Trend 3"],
#             "Regulatory": ["Trend 1", "Trend 2", "Trend 3"]
#         }}

#         Only return the JSON object, nothing else.
#         """

#         # Call the Groq API
#         response = self.call_groq_api(prompt)
#         if response:
#             try:
#                 stirdeeper_data = json.loads(response)
#                 return stirdeeper_data
#             except json.JSONDecodeError:
#                 # If JSON parsing fails, return a fallback structure
#                 return {
#                     "Social": ["Social trend 1", "Social trend 2", "Social trend 3"],
#                     "Technological": ["Tech trend 1", "Tech trend 2", "Tech trend 3"],
#                     "Industry": ["Industry trend 1", "Industry trend 2", "Industry trend 3"],
#                     "Resources": ["Resource trend 1", "Resource trend 2", "Resource trend 3"],
#                     "Demographics": ["Demographic trend 1", "Demographic trend 2", "Demographic trend 3"],
#                     "Environmental": ["Environmental trend 1", "Environmental trend 2", "Environmental trend 3"],
#                     "Economics": ["Economic trend 1", "Economic trend 2", "Economic trend 3"],
#                     "Ethical": ["Ethical trend 1", "Ethical trend 2", "Ethical trend 3"],
#                     "Regulatory": ["Regulatory trend 1", "Regulatory trend 2", "Regulatory trend 3"]
#                 }
#         else:
#             # Fallback if API call fails
#             return {
#                 "Social": ["Social trend 1", "Social trend 2", "Social trend 3"],
#                 "Technological": ["Tech trend 1", "Tech trend 2", "Tech trend 3"],
#                 "Industry": ["Industry trend 1", "Industry trend 2", "Industry trend 3"],
#                 "Resources": ["Resource trend 1", "Resource trend 2", "Resource trend 3"],
#                 "Demographics": ["Demographic trend 1", "Demographic trend 2", "Demographic trend 3"],
#                 "Environmental": ["Environmental trend 1", "Environmental trend 2", "Environmental trend 3"],
#                 "Economics": ["Economic trend 1", "Economic trend 2", "Economic trend 3"],
#                 "Ethical": ["Ethical trend 1", "Ethical trend 2", "Ethical trend 3"],
#                 "Regulatory": ["Regulatory trend 1", "Regulatory trend 2", "Regulatory trend 3"]
#             }
        
#     def add_custom_signal(self, title, strength, description):
#         """Add a custom signal to the list"""
#         signal = {
#             "title": title,
#             "strength": strength,
#             "description": description,
#             "timestamp": time.time()
#         }
#         self.session_state['custom_signals'].append(signal)
#         return signal
    
#     def get_all_signals(self):
#         """Get all signals (extracted and custom)"""
#         all_signals = {
#             "strong": self.session_state['extracted_signals']['strong'].copy(),
#             "weak": self.session_state['extracted_signals']['weak'].copy()
#         }
        
#         # Add custom signals
#         for signal in self.session_state['custom_signals']:
#             if signal['strength'] == 'Strong':
#                 all_signals['strong'].append(f"{signal['title']}: {signal['description']}")
#             else:
#                 all_signals['weak'].append(f"{signal['title']}: {signal['description']}")
        
#         return all_signals
    
#     def save_interview_questions(self, challenge, opportunity, success):
#         """Save the standard interview questions"""
#         self.session_state['interview_questions']['challenge'] = challenge
#         self.session_state['interview_questions']['opportunity'] = opportunity
#         self.session_state['interview_questions']['success'] = success
#         return True
    
#     def add_custom_question(self, question):
#         """Add a custom interview question"""
#         if question.strip():
#             self.session_state['interview_questions']['custom'].append(question)
#             return True
#         return False
    
#     def get_interview_questions(self):
#         """Get all interview questions"""
#         return self.session_state['interview_questions']
    
#     def export_interview_questions(self):
#         """Export interview questions as a text file"""
#         questions_text = "STAKEHOLDER INTERVIEW QUESTIONS\n\n"
#         questions_text += f"Project: {self.session_state['project_data'].get('project_name', 'N/A')}\n"
#         questions_text += f"Domain: {self.session_state['project_data'].get('domain', 'N/A')}\n\n"
#         questions_text += "CHALLENGE QUESTION:\n"
#         questions_text += self.session_state['interview_questions']['challenge'] + "\n\n"
#         questions_text += "OPPORTUNITY QUESTION:\n"
#         questions_text += self.session_state['interview_questions']['opportunity'] + "\n\n"
#         questions_text += "SUCCESS QUESTION:\n"
#         questions_text += self.session_state['interview_questions']['success'] + "\n\n"
        
#         if self.session_state['interview_questions']['custom']:
#             questions_text += "CUSTOM QUESTIONS:\n"
#             for i, question in enumerate(self.session_state['interview_questions']['custom']):
#                 questions_text += f"{i+1}. {question}\n"
        
#         return questions_text
    
#     def process_uploaded_files(self, uploaded_files):
#         """Process uploaded files and extract signals"""
#         # Extract text from documents
#         text = self.extract_text_from_documents(uploaded_files)
        
#         # Store the extracted text for debugging
#         self.session_state['extracted_text'] = text
#         print(f"Extracted text length: {len(text)} characters")  # Debug log
        
#         # Get selected domain
#         domain_focus = self.session_state.get('selected_domain', "Custom Domain")
#         print(f"Selected domain: {domain_focus}")  # Debug log
        
#         # Extract signals
#         strong_signals, weak_signals = self.extract_signals(text, domain_focus)
#         print(f"Extracted {len(strong_signals)} strong signals and {len(weak_signals)} weak signals")  # Debug log
        
#         # Save to session state
#         self.session_state['extracted_signals'] = {
#             'strong': strong_signals,
#             'weak': weak_signals
#         }
        
#         return {
#             'text': text,
#             'strong_signals': strong_signals,
#             'weak_signals': weak_signals
#         }

#     def update_project_data(self, project_name, domain):
#         """Update project data"""
#         self.session_state['project_data']['project_name'] = project_name
#         self.session_state['project_data']['domain'] = domain
#         return True
    
#     def complete_phase(self, phase_number):
#         """Mark a phase as completed"""
#         if phase_number not in self.session_state['completed_phases']:
#             self.session_state['completed_phases'].append(phase_number)
#         return True
    
#     def set_current_phase(self, phase_number):
#         """Set the current phase"""
#         self.session_state['current_phase'] = phase_number
#         return True
    
#     def get_progress_percentage(self):
#         """Calculate progress percentage"""
#         return (len(self.session_state['completed_phases']) / 6) * 100
    
#     def get_session_state(self):
#         """Get the current session state"""
#         return self.session_state















# #claude code 

# import os
# from groq import Groq
# import PyPDF2
# import io
# from typing import List, Dict, Any
# import json

# class DRIForesightProcessor:
#     def __init__(self, groq_api_key: str):
#         """Initialize the DRI Foresight processor with Groq API."""
#         self.client = Groq(api_key=groq_api_key)
#         self.model = "meta-llama/llama-4-scout-17b-16e-instruct"  # Using available model
        
#     def extract_text_from_pdf(self, pdf_file) -> str:
#         """Extract text content from uploaded PDF file."""
#         try:
#             pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file.read()))
#             text = ""
#             for page in pdf_reader.pages:
#                 text += page.extract_text() + "\n"
#             return text.strip()
#         except Exception as e:
#             return f"Error extracting PDF text: {str(e)}"
    
#     def generate_domain_map(self, domain: str, document_text: str, project_name: str) -> Dict[str, Any]:
#         """Generate domain map based on the selected domain and document content."""
        
#         prompt = f"""
#         You are an expert in foresight analysis and strategic planning. Based on the project "{project_name}" focusing on the domain "{domain}", 
#         analyze the following document content and create a comprehensive domain map.

#         Document Content:
#         {document_text[:3000]}  # Limit content to avoid token limits

#         Please generate a domain map with the following structure:
#         1. Central Domain (main focus area)
#         2. 5-7 key sub-domains or themes
#         3. Brief description for each sub-domain
#         4. Interconnections between domains

#         Format your response as a JSON object with this structure:
#         {{
#             "central_domain": "Main focus area title",
#             "description": "Brief description of the central domain",
#             "sub_domains": [
#                 {{
#                     "name": "Sub-domain name",
#                     "description": "Description of this sub-domain",
#                     "relevance": "High/Medium/Low"
#                 }}
#             ],
#             "interconnections": ["Brief description of how domains connect"]
#         }}

#         Keep the response focused and practical for foresight analysis.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert foresight analyst specializing in domain mapping and strategic analysis."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
            
#             # Try to parse as JSON, if fails return structured text
#             try:
#                 return json.loads(response_text)
#             except:
#                 return {
#                     "central_domain": f"Future of {domain}",
#                     "description": "AI-generated domain analysis",
#                     "raw_response": response_text
#                 }
                
#         except Exception as e:
#             return {"error": f"Failed to generate domain map: {str(e)}"}
    
#     def generate_signals(self, domain: str, document_text: str) -> Dict[str, List[Dict]]:
#         """Generate strong and weak signals based on document analysis."""
        
#         prompt = f"""
#         As a foresight expert analyzing the domain "{domain}", examine the following document content and identify:
        
#         1. STRONG SIGNALS: Clear, evident trends or changes that are already happening
#         2. WEAK SIGNALS: Early indicators of potential future changes that might be emerging

#         Document Content:
#         {document_text[:2500]}

#         Please provide 3-4 strong signals and 3-4 weak signals in the following JSON format:
#         {{
#             "strong_signals": [
#                 {{
#                     "title": "Signal title",
#                     "description": "Detailed description of the signal",
#                     "source": "Where this signal can be observed",
#                     "impact": "Potential impact description"
#                 }}
#             ],
#             "weak_signals": [
#                 {{
#                     "title": "Signal title", 
#                     "description": "Detailed description of the signal",
#                     "source": "Source or context",
#                     "potential": "Future potential or implications"
#                 }}
#             ]
#         }}

#         Focus on signals that are relevant to the domain and could impact future scenarios.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert in signal detection and trend analysis for foresight studies."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
            
#             try:
#                 return json.loads(response_text)
#             except:
#                 # Return default structure if parsing fails
#                 return {
#                     "strong_signals": [
#                         {
#                             "title": "Analysis Generated",
#                             "description": response_text[:200] + "...",
#                             "source": "AI Analysis",
#                             "impact": "Various impacts identified"
#                         }
#                     ],
#                     "weak_signals": [
#                         {
#                             "title": "Emerging Trends",
#                             "description": "Multiple weak signals detected in analysis",
#                             "source": "Document Analysis", 
#                             "potential": "Future implications being monitored"
#                         }
#                     ]
#                 }
                
#         except Exception as e:
#             return {"error": f"Failed to generate signals: {str(e)}"}
    
#     def generate_stirdeeper_analysis(self, domain: str, signals_data: Dict, document_text: str) -> Dict[str, List[str]]:
#         """Generate STIRDEEPER analysis based on signals and domain."""
        
#         # STIRDEEPER categories explanation
#         categories = {
#             "Social": "Social trends, cultural changes, demographic shifts",
#             "Technological": "Technological innovations, digital transformation",
#             "Industry": "Industry developments, business model changes", 
#             "Resources": "Natural resources, environmental factors",
#             "Demographics": "Population changes, age structures, migration",
#             "Economics": "Economic trends, financial factors, market changes",
#             "Environment": "Environmental changes, sustainability factors",
#             "Political": "Political developments, governance changes",
#             "Ethics": "Ethical considerations, value shifts",
#             "Regulatory": "Legal and regulatory changes"
#         }
        
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
#         all_signals = [s.get('title', '') + ": " + s.get('description', '') for s in strong_signals + weak_signals]
        
#         prompt = f"""
#         Analyze the domain "{domain}" using the STIRDEEPER framework. Based on the identified signals and document content, 
#         categorize relevant factors into each STIRDEEPER category.

#         Identified Signals:
#         {chr(10).join(all_signals[:10])}  # Limit to first 10 signals

#         Document Context:
#         {document_text[:2000]}

#         For each STIRDEEPER category, provide 2-4 relevant factors:
        
#         STIRDEEPER Categories:
#         - Social: {categories['Social']}
#         - Technological: {categories['Technological']}  
#         - Industry: {categories['Industry']}
#         - Resources: {categories['Resources']}
#         - Demographics: {categories['Demographics']}
#         - Economics: {categories['Economics']}
#         - Environment: {categories['Environment']}
#         - Political: {categories['Political']}
#         - Ethics: {categories['Ethics']}
#         - Regulatory: {categories['Regulatory']}

#         Provide response in JSON format:
#         {{
#             "Social": ["factor1", "factor2", "factor3"],
#             "Technological": ["factor1", "factor2", "factor3"],
#             ...
#         }}
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in STIRDEEPER analysis and strategic foresight."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
            
#             try:
#                 return json.loads(response_text)
#             except:
#                 # Return default STIRDEEPER structure if parsing fails
#                 return {
#                     "Social": ["Demographic shifts", "Cultural changes", "Social behavior evolution"],
#                     "Technological": ["Digital transformation", "Innovation adoption", "Tech infrastructure"],
#                     "Industry": ["Market evolution", "Business model changes", "Industry dynamics"],
#                     "Resources": ["Resource availability", "Natural capital", "Resource management"],
#                     "Demographics": ["Population trends", "Age structure changes", "Migration patterns"],
#                     "Economics": ["Economic growth patterns", "Market forces", "Financial trends"],
#                     "Environment": ["Climate impacts", "Environmental sustainability", "Ecosystem changes"],
#                     "Political": ["Policy developments", "Governance changes", "Political stability"],
#                     "Ethics": ["Value shifts", "Ethical considerations", "Moral frameworks"],
#                     "Regulatory": ["Legal changes", "Regulatory frameworks", "Compliance requirements"]
#                 }
                
#         except Exception as e:
#             return {"error": f"Failed to generate STIRDEEPER analysis: {str(e)}"}

#     def generate_ai_suggestions(self, domain: str, signals_data: Dict) -> List[Dict]:
#         """Generate AI-powered suggestions for additional signals to consider."""
        
#         existing_signals = []
#         for signal in signals_data.get('strong_signals', []) + signals_data.get('weak_signals', []):
#             existing_signals.append(signal.get('title', ''))
        
#         prompt = f"""
#         Given the domain "{domain}" and the following existing signals, suggest 3-5 additional signals 
#         that should be monitored for comprehensive foresight analysis.

#         Existing Signals:
#         {chr(10).join(existing_signals)}

#         Provide suggestions for signals that:
#         1. Are not already covered
#         2. Are relevant to the domain
#         3. Could significantly impact future scenarios
#         4. Come from different perspectives or sectors

#         Format as JSON:
#         {{
#             "suggestions": [
#                 {{
#                     "title": "Suggested signal title",
#                     "description": "Why this signal is important to monitor",
#                     "category": "Strong/Weak",
#                     "rationale": "Why this wasn't covered in existing signals"
#                 }}
#             ]
#         }}
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in signal detection and strategic foresight analysis."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1000,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
            
#             try:
#                 result = json.loads(response_text)
#                 return result.get('suggestions', [])
#             except:
#                 return [
#                     {
#                         "title": "AI-Generated Suggestion",
#                         "description": "Additional signals were identified for monitoring",
#                         "category": "Weak",
#                         "rationale": "Comprehensive coverage of the domain"
#                     }
#                 ]
                
#         except Exception as e:
#             return [{"error": f"Failed to generate suggestions: {str(e)}"}]


# # Utility functions for Streamlit integration
# def get_api_key():
#     """Get Groq API key from environment or user input."""
#     return os.getenv('GROQ_API_KEY', '')

# def initialize_processor():
#     """Initialize the DRI Foresight processor."""
#     api_key = get_api_key()
#     if not api_key:
#         raise ValueError("GROQ_API_KEY environment variable not set")
#     return DRIForesightProcessor(api_key)

















# #updated for strong ,week signal also AI Suggestion display

# import os
# from groq import Groq
# import PyPDF2
# import io
# from typing import List, Dict, Any
# import json
# import re

# class DRIForesightProcessor:
#     def __init__(self, groq_api_key: str):
#         """Initialize the DRI Foresight processor with Groq API."""
#         self.client = Groq(api_key=groq_api_key)
#         self.model = "meta-llama/llama-4-scout-17b-16e-instruct"  # Using available model
        
#     def extract_text_from_pdf(self, pdf_file) -> str:
#         """Extract text content from uploaded PDF file."""
#         try:
#             pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file.read()))
#             text = ""
#             for page in pdf_reader.pages:
#                 text += page.extract_text() + "\n"
#             return text.strip()
#         except Exception as e:
#             return f"Error extracting PDF text: {str(e)}"
    
#     def _parse_json_response(self, response_text: str) -> Dict[str, Any]:
#         """Parse JSON from AI response, handling markdown code blocks."""
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except json.JSONDecodeError:
#             # Try to extract JSON from markdown code blocks
#             json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#             if json_match:
#                 try:
#                     return json.loads(json_match.group(1))
#                 except json.JSONDecodeError:
#                     pass
            
#             # If no valid JSON found, return raw response for debugging
#             return {
#                 "error": "Failed to parse JSON response",
#                 "raw_response": response_text
#             }
    
#     def generate_domain_map(self, domain: str, document_text: str, project_name: str) -> Dict[str, Any]:
#         """Generate domain map based on the selected domain and document content."""
        
#         prompt = f"""
#         You are an expert in foresight analysis and strategic planning. Based on the project "{project_name}" focusing on the domain "{domain}", 
#         analyze the following document content and create a comprehensive domain map.

#         Document Content:
#         {document_text[:3000]}  # Limit content to avoid token limits

#         Please generate a domain map with the following structure:
#         1. Central Domain (main focus area)
#         2. 5-7 key sub-domains or themes
#         3. Brief description for each sub-domain
#         4. Interconnections between domains

#         Format your response as a JSON object with this structure:
#         {{
#             "central_domain": "Main focus area title",
#             "description": "Brief description of the central domain",
#             "sub_domains": [
#                 {{
#                     "name": "Sub-domain name",
#                     "description": "Description of this sub-domain",
#                     "relevance": "High/Medium/Low"
#                 }}
#             ],
#             "interconnections": ["Brief description of how domains connect"]
#         }}

#         Keep the response focused and practical for foresight analysis.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert foresight analyst specializing in domain mapping and strategic analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate domain map: {str(e)}"}
    
#     def generate_signals(self, domain: str, document_text: str) -> Dict[str, List[Dict]]:
#         """Generate strong and weak signals based on document analysis."""
        
#         prompt = f"""
#         As a foresight expert analyzing the domain "{domain}", examine the following document content and identify:
        
#         1. STRONG SIGNALS: Clear, evident trends or changes that are already happening
#         2. WEAK SIGNALS: Early indicators of potential future changes that might be emerging

#         Document Content:
#         {document_text[:2500]}

#         Please provide 3-4 strong signals and 3-4 weak signals in the following JSON format:
#         {{
#             "strong_signals": [
#                 {{
#                     "title": "Signal title",
#                     "description": "Detailed description of the signal",
#                     "source": "Where this signal can be observed",
#                     "impact": "Potential impact description"
#                 }}
#             ],
#             "weak_signals": [
#                 {{
#                     "title": "Signal title", 
#                     "description": "Detailed description of the signal",
#                     "source": "Source or context",
#                     "potential": "Future potential or implications"
#                 }}
#             ]
#         }}

#         Focus on signals that are relevant to the domain and could impact future scenarios.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert in signal detection and trend analysis for foresight studies. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate signals: {str(e)}"}
    
#     def generate_stirdeeper_analysis(self, domain: str, signals_data: Dict, document_text: str) -> Dict[str, List[str]]:
#         """Generate STIRDEEPER analysis based on signals and domain."""
        
#         # STIRDEEPER categories explanation
#         categories = {
#             "Social": "Social trends, cultural changes, demographic shifts",
#             "Technological": "Technological innovations, digital transformation",
#             "Industry": "Industry developments, business model changes", 
#             "Resources": "Natural resources, environmental factors",
#             "Demographics": "Population changes, age structures, migration",
#             "Economics": "Economic trends, financial factors, market changes",
#             "Environment": "Environmental changes, sustainability factors",
#             "Political": "Political developments, governance changes",
#             "Ethics": "Ethical considerations, value shifts",
#             "Regulatory": "Legal and regulatory changes"
#         }
        
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
#         all_signals = [s.get('title', '') + ": " + s.get('description', '') for s in strong_signals + weak_signals]
        
#         prompt = f"""
#         Analyze the domain "{domain}" using the STIRDEEPER framework. Based on the identified signals and document content, 
#         categorize relevant factors into each STIRDEEPER category.

#         Identified Signals:
#         {chr(10).join(all_signals[:10])}  # Limit to first 10 signals

#         Document Context:
#         {document_text[:2000]}

#         For each STIRDEEPER category, provide 2-4 relevant factors:
        
#         STIRDEEPER Categories:
#         - Social: {categories['Social']}
#         - Technological: {categories['Technological']}  
#         - Industry: {categories['Industry']}
#         - Resources: {categories['Resources']}
#         - Demographics: {categories['Demographics']}
#         - Economics: {categories['Economics']}
#         - Environment: {categories['Environment']}
#         - Political: {categories['Political']}
#         - Ethics: {categories['Ethics']}
#         - Regulatory: {categories['Regulatory']}

#         Provide response in JSON format:
#         {{
#             "Social": ["factor1", "factor2", "factor3"],
#             "Technological": ["factor1", "factor2", "factor3"],
#             "Industry": ["factor1", "factor2", "factor3"],
#             "Resources": ["factor1", "factor2", "factor3"],
#             "Demographics": ["factor1", "factor2", "factor3"],
#             "Economics": ["factor1", "factor2", "factor3"],
#             "Environment": ["factor1", "factor2", "factor3"],
#             "Political": ["factor1", "factor2", "factor3"],
#             "Ethics": ["factor1", "factor2", "factor3"],
#             "Regulatory": ["factor1", "factor2", "factor3"]
#         }}
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in STIRDEEPER analysis and strategic foresight. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate STIRDEEPER analysis: {str(e)}"}

#     def generate_ai_suggestions(self, domain: str, signals_data: Dict) -> List[Dict]:
#         """Generate AI-powered suggestions for additional signals to consider."""
        
#         existing_signals = []
#         for signal in signals_data.get('strong_signals', []) + signals_data.get('weak_signals', []):
#             existing_signals.append(signal.get('title', ''))
        
#         prompt = f"""
#         Given the domain "{domain}" and the following existing signals, suggest 3-5 additional signals 
#         that should be monitored for comprehensive foresight analysis.

#         Existing Signals:
#         {chr(10).join(existing_signals)}

#         Provide suggestions for signals that:
#         1. Are not already covered
#         2. Are relevant to the domain
#         3. Could significantly impact future scenarios
#         4. Come from different perspectives or sectors

#         Format as JSON:
#         {{
#             "suggestions": [
#                 {{
#                     "title": "Suggested signal title",
#                     "description": "Why this signal is important to monitor",
#                     "category": "Strong/Weak",
#                     "rationale": "Why this wasn't covered in existing signals"
#                 }}
#             ]
#         }}
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in signal detection and strategic foresight analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1000,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             parsed_response = self._parse_json_response(response_text)
            
#             if 'error' in parsed_response:
#                 return [{"error": parsed_response['error'], "raw_response": parsed_response.get('raw_response', '')}]
            
#             return parsed_response.get('suggestions', [])
                
#         except Exception as e:
#             return [{"error": f"Failed to generate suggestions: {str(e)}"}]


# # Utility functions for Streamlit integration
# def get_api_key():
#     """Get Groq API key from environment or user input."""
#     return os.getenv('GROQ_API_KEY', '')

# def initialize_processor():
#     """Initialize the DRI Foresight processor."""
#     api_key = get_api_key()
#     if not api_key:
#         raise ValueError("GROQ_API_KEY environment variable not set")
#     return DRIForesightProcessor(api_key)















#08-08-2025
#updated the generate_stirdeeper_analysis function stirdeeper better output
#added the new function  _parse_json_response 

# import os
# from groq import Groq
# import PyPDF2
# import io
# from typing import List, Dict, Any
# import json
# import re

# class DRIForesightProcessor:
#     def __init__(self, groq_api_key: str):
#         """Initialize the DRI Foresight processor with Groq API."""
#         self.client = Groq(api_key=groq_api_key)
#         self.model = "meta-llama/llama-4-scout-17b-16e-instruct"  # Using available model
        
#     def extract_text_from_pdf(self, pdf_file) -> str:
#         """Extract text content from uploaded PDF file."""
#         try:
#             pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file.read()))
#             text = ""
#             for page in pdf_reader.pages:
#                 text += page.extract_text() + "\n"
#             return text.strip()
#         except Exception as e:
#             return f"Error extracting PDF text: {str(e)}"
    
#     def _parse_json_response(self, response_text: str) -> Dict[str, Any]:
#         """Parse JSON from AI response, handling markdown code blocks."""
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except json.JSONDecodeError:
#             # Try to extract JSON from markdown code blocks
#             json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#             if json_match:
#                 try:
#                     return json.loads(json_match.group(1))
#                 except json.JSONDecodeError:
#                     pass
            
#             # If no valid JSON found, return raw response for debugging
#             return {
#                 "error": "Failed to parse JSON response",
#                 "raw_response": response_text
#             }
    
#     def generate_domain_map(self, domain: str, document_text: str, project_name: str) -> Dict[str, Any]:
#         """Generate domain map based on the selected domain and document content."""
        
#         prompt = f"""
#         You are an expert in foresight analysis and strategic planning. Based on the project "{project_name}" focusing on the domain "{domain}", 
#         analyze the following document content and create a comprehensive domain map.

#         Document Content:
#         {document_text[:3000]}  # Limit content to avoid token limits

#         Please generate a domain map with the following structure:
#         1. Central Domain (main focus area)
#         2. 5-7 key sub-domains or themes
#         3. Brief description for each sub-domain
#         4. Interconnections between domains

#         Format your response as a JSON object with this structure:
#         {{
#             "central_domain": "Main focus area title",
#             "description": "Brief description of the central domain",
#             "sub_domains": [
#                 {{
#                     "name": "Sub-domain name",
#                     "description": "Description of this sub-domain",
#                     "relevance": "High/Medium/Low"
#                 }}
#             ],
#             "interconnections": ["Brief description of how domains connect"]
#         }}

#         Keep the response focused and practical for foresight analysis.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert foresight analyst specializing in domain mapping and strategic analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate domain map: {str(e)}"}
    
#     def generate_signals(self, domain: str, document_text: str) -> Dict[str, List[Dict]]:
#         """Generate strong and weak signals based on document analysis."""
        
#         prompt = f"""
#         As a foresight expert analyzing the domain "{domain}", examine the following document content and identify:
        
#         1. STRONG SIGNALS: Clear, evident trends or changes that are already happening
#         2. WEAK SIGNALS: Early indicators of potential future changes that might be emerging

#         Document Content:
#         {document_text[:2500]}

#         Please provide 3-4 strong signals and 3-4 weak signals in the following JSON format:
#         {{
#             "strong_signals": [
#                 {{
#                     "title": "Signal title",
#                     "description": "Detailed description of the signal",
#                     "source": "Where this signal can be observed",
#                     "impact": "Potential impact description"
#                 }}
#             ],
#             "weak_signals": [
#                 {{
#                     "title": "Signal title", 
#                     "description": "Detailed description of the signal",
#                     "source": "Source or context",
#                     "potential": "Future potential or implications"
#                 }}
#             ]
#         }}

#         Focus on signals that are relevant to the domain and could impact future scenarios.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert in signal detection and trend analysis for foresight studies. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate signals: {str(e)}"}
    
#     # def generate_stirdeeper_analysis(self, domain: str, signals_data: Dict, document_text: str) -> Dict[str, List[str]]:
#     #     """Generate STIRDEEPER analysis based on signals and domain."""
        
#     #     # STIRDEEPER categories explanation
#     #     categories = {
#     #         "Social": "Social trends, cultural changes, demographic shifts",
#     #         "Technological": "Technological innovations, digital transformation",
#     #         "Industry": "Industry developments, business model changes", 
#     #         "Resources": "Natural resources, environmental factors",
#     #         "Demographics": "Population changes, age structures, migration",
#     #         "Economics": "Economic trends, financial factors, market changes",
#     #         "Environment": "Environmental changes, sustainability factors",
#     #         "Political": "Political developments, governance changes",
#     #         "Ethics": "Ethical considerations, value shifts",
#     #         "Regulatory": "Legal and regulatory changes"
#     #     }
        
#     #     strong_signals = signals_data.get('strong_signals', [])
#     #     weak_signals = signals_data.get('weak_signals', [])
#     #     all_signals = [s.get('title', '') + ": " + s.get('description', '') for s in strong_signals + weak_signals]
        
#     #     prompt = f"""
#     #     Analyze the domain "{domain}" using the STIRDEEPER framework. Based on the identified signals and document content, 
#     #     categorize relevant factors into each STIRDEEPER category.

#     #     Identified Signals:
#     #     {chr(10).join(all_signals[:10])}  # Limit to first 10 signals

#     #     Document Context:
#     #     {document_text[:2000]}

#     #     For each STIRDEEPER category, provide 2-4 relevant factors:
        
#     #     STIRDEEPER Categories:
#     #     - Social: {categories['Social']}
#     #     - Technological: {categories['Technological']}  
#     #     - Industry: {categories['Industry']}
#     #     - Resources: {categories['Resources']}
#     #     - Demographics: {categories['Demographics']}
#     #     - Economics: {categories['Economics']}
#     #     - Environment: {categories['Environment']}
#     #     - Political: {categories['Political']}
#     #     - Ethics: {categories['Ethics']}
#     #     - Regulatory: {categories['Regulatory']}

#     #     Provide response in JSON format:
#     #     {{
#     #         "Social": ["factor1", "factor2", "factor3"],
#     #         "Technological": ["factor1", "factor2", "factor3"],
#     #         "Industry": ["factor1", "factor2", "factor3"],
#     #         "Resources": ["factor1", "factor2", "factor3"],
#     #         "Demographics": ["factor1", "factor2", "factor3"],
#     #         "Economics": ["factor1", "factor2", "factor3"],
#     #         "Environment": ["factor1", "factor2", "factor3"],
#     #         "Political": ["factor1", "factor2", "factor3"],
#     #         "Ethics": ["factor1", "factor2", "factor3"],
#     #         "Regulatory": ["factor1", "factor2", "factor3"]
#     #     }}
#     #     """
        
#     #     try:
#     #         chat_completion = self.client.chat.completions.create(
#     #             messages=[
#     #                 {
#     #                     "role": "system",
#     #                     "content": "You are an expert in STIRDEEPER analysis and strategic foresight. Always respond with valid JSON format."
#     #                 },
#     #                 {"role": "user", "content": prompt}
#     #             ],
#     #             model=self.model,
#     #             max_tokens=1500,
#     #             temperature=0.7
#     #         )
            
#     #         response_text = chat_completion.choices[0].message.content
#     #         return self._parse_json_response(response_text)
                
#     #     except Exception as e:
#     #         return {"error": f"Failed to generate STIRDEEPER analysis: {str(e)}"}


#     def generate_stirdeeper_analysis(self, domain: str, signals_data: Dict, document_text: str) -> Dict[str, List[str]]:
#         """Generate comprehensive STIRDEEPER analysis based on signals and domain."""
        
#         # Extract and format signals better
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
        
#         # Create comprehensive signal descriptions
#         signal_descriptions = []
#         for signal in strong_signals:
#             title = signal.get('title', 'Unknown')
#             desc = signal.get('description', '')
#             category = signal.get('category', 'General')
#             signal_descriptions.append(f"STRONG: {title} - {desc} (Category: {category})")
        
#         for signal in weak_signals:
#             title = signal.get('title', 'Unknown')
#             desc = signal.get('description', '')
#             category = signal.get('category', 'General')
#             signal_descriptions.append(f"WEAK: {title} - {desc} (Category: {category})")
        
#         # Enhanced prompt with specific instructions
#         prompt = f"""
#         You are conducting a comprehensive STIRDEEPER analysis for the domain: "{domain}"

#         CONTEXT:
#         - Domain: {domain}
#         - Available Signals: {len(signal_descriptions)} signals identified
#         - Document Context Available: {'Yes' if document_text else 'No'}

#         SIGNALS TO ANALYZE:
#         {chr(10).join(signal_descriptions[:15])}

#         DOCUMENT CONTEXT:
#         {document_text[:3000] if document_text else "No document context provided"}

#         TASK: Analyze ALL available information and provide 3-5 relevant factors for EACH STIRDEEPER category. 
#         Even if direct evidence is limited, use logical inference and domain knowledge.

#         STIRDEEPER FRAMEWORK DEFINITIONS:
#         - Social: Cultural trends, social movements, lifestyle changes, community behaviors, social media impact
#         - Technological: Digital innovations, emerging tech, automation, AI, digital transformation, tech adoption
#         - Industry: Sector developments, competitive dynamics, business models, market structure changes
#         - Resources: Human resources, financial resources, natural resources, infrastructure, capabilities
#         - Demographics: Age distribution, population growth, migration patterns, generational changes, diversity
#         - Economics: Economic conditions, funding, revenue models, cost structures, market size, economic policies
#         - Environment: Climate factors, sustainability, environmental regulations, green initiatives, resource scarcity
#         - Political: Government policies, political stability, public sector initiatives, governance changes, regulations
#         - Ethics: Moral considerations, fairness, privacy concerns, social responsibility, ethical dilemmas
#         - Regulatory: Laws, compliance requirements, regulatory frameworks, policy changes, legal constraints

#         INSTRUCTIONS:
#         1. For each category, provide 3-5 specific, actionable factors
#         2. Base factors on signals, document content, and logical domain analysis
#         3. If direct evidence is limited, use reasonable inference
#         4. Make factors specific to the "{domain}" domain
#         5. Ensure NO category is left empty
#         6. Focus on factors that could impact future development

#         REQUIRED JSON FORMAT (ensure ALL categories have factors):
#         {{
#             "Social": ["factor1", "factor2", "factor3", "factor4"],
#             "Technological": ["factor1", "factor2", "factor3", "factor4"],
#             "Industry": ["factor1", "factor2", "factor3", "factor4"],
#             "Resources": ["factor1", "factor2", "factor3", "factor4"],
#             "Demographics": ["factor1", "factor2", "factor3", "factor4"],
#             "Economics": ["factor1", "factor2", "factor3", "factor4"],
#             "Environment": ["factor1", "factor2", "factor3", "factor4"],
#             "Political": ["factor1", "factor2", "factor3", "factor4"],
#             "Ethics": ["factor1", "factor2", "factor3", "factor4"],
#             "Regulatory": ["factor1", "factor2", "factor3", "factor4"]
#         }}

#         CRITICAL: Every category must contain at least 3 factors. Use domain expertise to infer factors even if not explicitly mentioned in signals.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": """You are a senior strategic foresight analyst specializing in STIRDEEPER methodology. 
#                         Your role is to provide comprehensive analysis across all dimensions, ensuring no category is left empty. 
#                         You must use both explicit evidence and reasonable inference based on domain expertise.
#                         Always respond with valid, complete JSON containing factors for all 10 categories."""
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=2000,  # Increased token limit
#                 temperature=0.6  # Balanced creativity and consistency
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             # print(f"Raw STIRDEEPER Response: {response_text}")  # Debug logging
            
#             # Enhanced JSON parsing
#             parsed_result = self._parse_json_response(response_text)
            
#             # Validate and ensure all categories have content
#             stirdeeper_categories = [
#                 "Social", "Technological", "Industry", "Resources", "Demographics",
#                 "Economics", "Environment", "Political", "Ethics", "Regulatory"
#             ]
            
#             # Fill empty categories with generic factors if needed
#             for category in stirdeeper_categories:
#                 if category not in parsed_result or not parsed_result[category]:
#                     parsed_result[category] = [
#                         f"General {category.lower()} considerations for {domain}",
#                         f"Potential {category.lower()} impacts on sector development", 
#                         f"Future {category.lower()} trends affecting {domain}"
#                     ]
            
#             # print(f"Final STIRDEEPER Result: {parsed_result}")  # Debug logging
#             return parsed_result
                    
#         except Exception as e:
#             # print(f"STIRDEEPER Generation Error: {str(e)}")
#             # Return template with placeholder content instead of error
#             return {
#                 "Social": [f"Social factors affecting {domain}", "Community engagement patterns", "Cultural adoption trends"],
#                 "Technological": [f"Technology trends in {domain}", "Digital transformation impacts", "Innovation opportunities"],
#                 "Industry": [f"Industry developments in {domain}", "Market competition dynamics", "Business model evolution"],
#                 "Resources": [f"Resource requirements for {domain}", "Infrastructure needs", "Capability gaps"],
#                 "Demographics": [f"Demographic trends affecting {domain}", "Target population changes", "Generational preferences"],
#                 "Economics": [f"Economic factors in {domain}", "Funding availability", "Cost considerations"],
#                 "Environment": [f"Environmental impact of {domain}", "Sustainability requirements", "Climate considerations"],
#                 "Political": [f"Political factors affecting {domain}", "Government support", "Policy implications"],
#                 "Ethics": [f"Ethical considerations in {domain}", "Social responsibility", "Fair access issues"],
#                 "Regulatory": [f"Regulatory framework for {domain}", "Compliance requirements", "Legal considerations"]
#             }

#     # def _parse_json_response(self, response_text: str) -> Dict:
#     #     """Enhanced JSON parsing with better error handling."""
#     #     import json
#     #     import re
        
#     #     try:
#     #         # First try direct JSON parsing
#     #         return json.loads(response_text)
#     #     except:
#     #         try:
#     #             # Look for JSON in code blocks
#     #             json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#     #             if json_match:
#     #                 return json.loads(json_match.group(1))
                
#     #             # Look for JSON-like structure without code blocks
#     #             json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
#     #             if json_match:
#     #                 return json.loads(json_match.group(0))
                    
#     #         except Exception as e:
#     #             pass
#     #             # print(f"JSON parsing error: {e}")
                
#     #         # Return empty dict if all parsing fails
#     #         return {}

#     def generate_ai_suggestions(self, domain: str, signals_data: Dict) -> List[Dict]:
#         """Generate AI-powered suggestions for additional signals to consider."""
        
#         existing_signals = []
#         for signal in signals_data.get('strong_signals', []) + signals_data.get('weak_signals', []):
#             existing_signals.append(signal.get('title', ''))
        
#         prompt = f"""
#         Given the domain "{domain}" and the following existing signals, suggest 3-5 additional signals 
#         that should be monitored for comprehensive foresight analysis.

#         Existing Signals:
#         {chr(10).join(existing_signals)}

#         Provide suggestions for signals that:
#         1. Are not already covered
#         2. Are relevant to the domain
#         3. Could significantly impact future scenarios
#         4. Come from different perspectives or sectors

#         Format as JSON:
#         {{
#             "suggestions": [
#                 {{
#                     "title": "Suggested signal title",
#                     "description": "Why this signal is important to monitor",
#                     "category": "Strong/Weak",
#                     "rationale": "Why this wasn't covered in existing signals"
#                 }}
#             ]
#         }}
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in signal detection and strategic foresight analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1000,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             parsed_response = self._parse_json_response(response_text)
            
#             if 'error' in parsed_response:
#                 return [{"error": parsed_response['error'], "raw_response": parsed_response.get('raw_response', '')}]
            
#             return parsed_response.get('suggestions', [])
                
#         except Exception as e:
#             return [{"error": f"Failed to generate suggestions: {str(e)}"}]


# # Utility functions for Streamlit integration
# def get_api_key():
#     """Get Groq API key from environment or user input."""
#     return os.getenv('GROQ_API_KEY', '')

# def initialize_processor():
#     """Initialize the DRI Foresight processor."""
#     api_key = get_api_key()
#     if not api_key:
#         raise ValueError("GROQ_API_KEY environment variable not set")
#     return DRIForesightProcessor(api_key)













# #09-08-2025
# #as of now ok

# import os
# from groq import Groq
# import PyPDF2
# import io
# from typing import List, Dict, Any
# import json
# import re

# class DRIForesightProcessor:
#     def __init__(self, groq_api_key: str):
#         """Initialize the DRI Foresight processor with Groq API."""
#         self.client = Groq(api_key=groq_api_key)
#         self.model = "meta-llama/llama-4-scout-17b-16e-instruct"  # Using available model
        
#     def extract_text_from_pdf(self, pdf_file) -> str:
#         """Extract text content from uploaded PDF file."""
#         try:
#             pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file.read()))
#             text = ""
#             for page in pdf_reader.pages:
#                 text += page.extract_text() + "\n"
#             return text.strip()
#         except Exception as e:
#             return f"Error extracting PDF text: {str(e)}"
    
#     def _parse_json_response(self, response_text: str) -> Dict[str, Any]:
#         """Parse JSON from AI response, handling markdown code blocks."""
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except json.JSONDecodeError:
#             # Try to extract JSON from markdown code blocks
#             json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#             if json_match:
#                 try:
#                     return json.loads(json_match.group(1))
#                 except json.JSONDecodeError:
#                     pass
            
#             # If no valid JSON found, return raw response for debugging
#             return {
#                 "error": "Failed to parse JSON response",
#                 "raw_response": response_text
#             }
    
#     def generate_domain_map(self, domain: str, document_text: str, project_name: str) -> Dict[str, Any]:
#         """Generate domain map based on the selected domain and document content."""
        
#         prompt = f"""
#         You are an expert in foresight analysis and strategic planning. Based on the project "{project_name}" focusing on the domain "{domain}", 
#         analyze the following document content and create a comprehensive domain map.

#         Document Content:
#         {document_text[:3000]}  # Limit content to avoid token limits

#         Please generate a domain map with the following structure:
#         1. Central Domain (main focus area)
#         2. 5-7 key sub-domains or themes
#         3. Brief description for each sub-domain
#         4. Interconnections between domains

#         Format your response as a JSON object with this structure:
#         {{
#             "central_domain": "Main focus area title",
#             "description": "Brief description of the central domain",
#             "sub_domains": [
#                 {{
#                     "name": "Sub-domain name",
#                     "description": "Description of this sub-domain",
#                     "relevance": "High/Medium/Low"
#                 }}
#             ],
#             "interconnections": ["Brief description of how domains connect"]
#         }}

#         Keep the response focused and practical for foresight analysis.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert foresight analyst specializing in domain mapping and strategic analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate domain map: {str(e)}"}
    
#     def generate_signals(self, domain: str, document_text: str) -> Dict[str, List[Dict]]:
#         """Generate strong and weak signals based on document analysis."""
        
#         prompt = f"""
#         As a foresight expert analyzing the domain "{domain}", examine the following document content and identify:
        
#         1. STRONG SIGNALS: Clear, evident trends or changes that are already happening
#         2. WEAK SIGNALS: Early indicators of potential future changes that might be emerging

#         Document Content:
#         {document_text[:2500]}

#         Please provide 3-4 strong signals and 3-4 weak signals in the following JSON format:
#         {{
#             "strong_signals": [
#                 {{
#                     "title": "Signal title",
#                     "description": "Detailed description of the signal",
#                     "source": "Where this signal can be observed",
#                     "impact": "Potential impact description"
#                 }}
#             ],
#             "weak_signals": [
#                 {{
#                     "title": "Signal title", 
#                     "description": "Detailed description of the signal",
#                     "source": "Source or context",
#                     "potential": "Future potential or implications"
#                 }}
#             ]
#         }}

#         Focus on signals that are relevant to the domain and could impact future scenarios.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert in signal detection and trend analysis for foresight studies. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate signals: {str(e)}"}
    
#     def generate_stirdeeper_analysis(self, domain: str, signals_data: Dict, document_text: str) -> Dict[str, List[str]]:
#         """Generate comprehensive STIRDEEPER analysis based on signals and domain."""
        
#         # Extract and format signals better
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
        
#         # Create comprehensive signal descriptions
#         signal_descriptions = []
#         for signal in strong_signals:
#             title = signal.get('title', 'Unknown')
#             desc = signal.get('description', '')
#             category = signal.get('category', 'General')
#             signal_descriptions.append(f"STRONG: {title} - {desc} (Category: {category})")
        
#         for signal in weak_signals:
#             title = signal.get('title', 'Unknown')
#             desc = signal.get('description', '')
#             category = signal.get('category', 'General')
#             signal_descriptions.append(f"WEAK: {title} - {desc} (Category: {category})")
        
#         # Enhanced prompt with specific instructions
#         prompt = f"""
#         You are conducting a comprehensive STIRDEEPER analysis for the domain: "{domain}"

#         CONTEXT:
#         - Domain: {domain}
#         - Available Signals: {len(signal_descriptions)} signals identified
#         - Document Context Available: {'Yes' if document_text else 'No'}

#         SIGNALS TO ANALYZE:
#         {chr(10).join(signal_descriptions[:15])}

#         DOCUMENT CONTEXT:
#         {document_text[:3000] if document_text else "No document context provided"}

#         TASK: Analyze ALL available information and provide 3-5 relevant factors for EACH STIRDEEPER category. 
#         Even if direct evidence is limited, use logical inference and domain knowledge.

#         STIRDEEPER FRAMEWORK DEFINITIONS:
#         - Social: Cultural trends, social movements, lifestyle changes, community behaviors, social media impact
#         - Technological: Digital innovations, emerging tech, automation, AI, digital transformation, tech adoption
#         - Industry: Sector developments, competitive dynamics, business models, market structure changes
#         - Resources: Human resources, financial resources, natural resources, infrastructure, capabilities
#         - Demographics: Age distribution, population growth, migration patterns, generational changes, diversity
#         - Economics: Economic conditions, funding, revenue models, cost structures, market size, economic policies
#         - Environment: Climate factors, sustainability, environmental regulations, green initiatives, resource scarcity
#         - Political: Government policies, political stability, public sector initiatives, governance changes, regulations
#         - Ethics: Moral considerations, fairness, privacy concerns, social responsibility, ethical dilemmas
#         - Regulatory: Laws, compliance requirements, regulatory frameworks, policy changes, legal constraints

#         INSTRUCTIONS:
#         1. For each category, provide 3-5 specific, actionable factors
#         2. Base factors on signals, document content, and logical domain analysis
#         3. If direct evidence is limited, use reasonable inference
#         4. Make factors specific to the "{domain}" domain
#         5. Ensure NO category is left empty
#         6. Focus on factors that could impact future development

#         REQUIRED JSON FORMAT (ensure ALL categories have factors):
#         {{
#             "Social": ["factor1", "factor2", "factor3", "factor4"],
#             "Technological": ["factor1", "factor2", "factor3", "factor4"],
#             "Industry": ["factor1", "factor2", "factor3", "factor4"],
#             "Resources": ["factor1", "factor2", "factor3", "factor4"],
#             "Demographics": ["factor1", "factor2", "factor3", "factor4"],
#             "Economics": ["factor1", "factor2", "factor3", "factor4"],
#             "Environment": ["factor1", "factor2", "factor3", "factor4"],
#             "Political": ["factor1", "factor2", "factor3", "factor4"],
#             "Ethics": ["factor1", "factor2", "factor3", "factor4"],
#             "Regulatory": ["factor1", "factor2", "factor3", "factor4"]
#         }}

#         CRITICAL: Every category must contain at least 3 factors. Use domain expertise to infer factors even if not explicitly mentioned in signals.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": """You are a senior strategic foresight analyst specializing in STIRDEEPER methodology. 
#                         Your role is to provide comprehensive analysis across all dimensions, ensuring no category is left empty. 
#                         You must use both explicit evidence and reasonable inference based on domain expertise.
#                         Always respond with valid, complete JSON containing factors for all 10 categories."""
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=2000,  # Increased token limit
#                 temperature=0.6  # Balanced creativity and consistency
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             # print(f"Raw STIRDEEPER Response: {response_text}")  # Debug logging
            
#             # Enhanced JSON parsing
#             parsed_result = self._parse_json_response(response_text)
            
#             # Validate and ensure all categories have content
#             stirdeeper_categories = [
#                 "Social", "Technological", "Industry", "Resources", "Demographics",
#                 "Economics", "Environment", "Political", "Ethics", "Regulatory"
#             ]
            
#             # Fill empty categories with generic factors if needed
#             for category in stirdeeper_categories:
#                 if category not in parsed_result or not parsed_result[category]:
#                     parsed_result[category] = [
#                         f"General {category.lower()} considerations for {domain}",
#                         f"Potential {category.lower()} impacts on sector development", 
#                         f"Future {category.lower()} trends affecting {domain}"
#                     ]
            
#             # print(f"Final STIRDEEPER Result: {parsed_result}")  # Debug logging
#             return parsed_result
                    
#         except Exception as e:
#             # print(f"STIRDEEPER Generation Error: {str(e)}")
#             # Return template with placeholder content instead of error
#             return {
#                 "Social": [f"Social factors affecting {domain}", "Community engagement patterns", "Cultural adoption trends"],
#                 "Technological": [f"Technology trends in {domain}", "Digital transformation impacts", "Innovation opportunities"],
#                 "Industry": [f"Industry developments in {domain}", "Market competition dynamics", "Business model evolution"],
#                 "Resources": [f"Resource requirements for {domain}", "Infrastructure needs", "Capability gaps"],
#                 "Demographics": [f"Demographic trends affecting {domain}", "Target population changes", "Generational preferences"],
#                 "Economics": [f"Economic factors in {domain}", "Funding availability", "Cost considerations"],
#                 "Environment": [f"Environmental impact of {domain}", "Sustainability requirements", "Climate considerations"],
#                 "Political": [f"Political factors affecting {domain}", "Government support", "Policy implications"],
#                 "Ethics": [f"Ethical considerations in {domain}", "Social responsibility", "Fair access issues"],
#                 "Regulatory": [f"Regulatory framework for {domain}", "Compliance requirements", "Legal considerations"]
#             }

#     def _parse_json_response(self, response_text: str) -> Dict:
#         """Enhanced JSON parsing with better error handling."""
#         import json
#         import re
        
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except:
#             try:
#                 # Look for JSON in code blocks
#                 json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#                 if json_match:
#                     return json.loads(json_match.group(1))
                
#                 # Look for JSON-like structure without code blocks
#                 json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
#                 if json_match:
#                     return json.loads(json_match.group(0))
                    
#             except Exception as e:
#                 pass
#                 # print(f"JSON parsing error: {e}")
                
#             # Return empty dict if all parsing fails
#             return {}

#     def generate_ai_suggestions(self, domain: str, signals_data: Dict) -> List[Dict]:
#         """Generate AI-powered suggestions for additional signals to consider."""
        
#         existing_signals = []
#         for signal in signals_data.get('strong_signals', []) + signals_data.get('weak_signals', []):
#             existing_signals.append(signal.get('title', ''))
        
#         prompt = f"""
#         Given the domain "{domain}" and the following existing signals, suggest 3-5 additional signals 
#         that should be monitored for comprehensive foresight analysis.

#         Existing Signals:
#         {chr(10).join(existing_signals)}

#         Provide suggestions for signals that:
#         1. Are not already covered
#         2. Are relevant to the domain
#         3. Could significantly impact future scenarios
#         4. Come from different perspectives or sectors

#         Format as JSON:
#         {{
#             "suggestions": [
#                 {{
#                     "title": "Suggested signal title",
#                     "description": "Why this signal is important to monitor",
#                     "category": "Strong/Weak",
#                     "rationale": "Why this wasn't covered in existing signals"
#                 }}
#             ]
#         }}
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in signal detection and strategic foresight analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1000,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             parsed_response = self._parse_json_response(response_text)
            
#             if 'error' in parsed_response:
#                 return [{"error": parsed_response['error'], "raw_response": parsed_response.get('raw_response', '')}]
            
#             return parsed_response.get('suggestions', [])
                
#         except Exception as e:
#             return [{"error": f"Failed to generate suggestions: {str(e)}"}]


# # Utility functions for Streamlit integration
# def get_api_key():
#     """Get Groq API key from environment or user input."""
#     return os.getenv('GROQ_API_KEY', '')

# def initialize_processor():
#     """Initialize the DRI Foresight processor."""
#     api_key = get_api_key()
#     if not api_key:
#         raise ValueError("GROQ_API_KEY environment variable not set")
#     return DRIForesightProcessor(api_key)












# #09-08-2025
# #added new function extract_text_from_file for upload signal in phase 2

# import os
# from groq import Groq
# import PyPDF2
# import io
# from typing import List, Dict, Any
# import json
# import re

# class DRIForesightProcessor:
#     def __init__(self, groq_api_key: str):
#         """Initialize the DRI Foresight processor with Groq API."""
#         self.client = Groq(api_key=groq_api_key)
#         self.model = "meta-llama/llama-4-scout-17b-16e-instruct"  # Using available model
        
#     def extract_text_from_pdf(self, pdf_file) -> str:
#         """Extract text content from uploaded PDF file."""
#         try:
#             pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file.read()))
#             text = ""
#             for page in pdf_reader.pages:
#                 text += page.extract_text() + "\n"
#             return text.strip()
#         except Exception as e:
#             return f"Error extracting PDF text: {str(e)}"

#     def extract_text_from_file(self, file) -> str:
#         """Extract text content from uploaded file (supports multiple formats)."""
#         try:
#             file_extension = file.name.split('.')[-1].lower()
            
#             if file_extension == 'pdf':
#                 return self.extract_text_from_pdf(file)
#             elif file_extension in ['txt']:
#                 return file.read().decode('utf-8')
#             elif file_extension in ['csv']:
#                 import pandas as pd
#                 df = pd.read_csv(file)
#                 return df.to_string()
#             else:
#                 # For other formats, try to read as text
#                 try:
#                     return file.read().decode('utf-8')
#                 except:
#                     return f"Could not extract text from {file.name}"
#         except Exception as e:
#             return f"Error extracting text from {file.name}: {str(e)}"
    
#     def _parse_json_response(self, response_text: str) -> Dict[str, Any]:
#         """Parse JSON from AI response, handling markdown code blocks."""
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except json.JSONDecodeError:
#             # Try to extract JSON from markdown code blocks
#             json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#             if json_match:
#                 try:
#                     return json.loads(json_match.group(1))
#                 except json.JSONDecodeError:
#                     pass
            
#             # If no valid JSON found, return raw response for debugging
#             return {
#                 "error": "Failed to parse JSON response",
#                 "raw_response": response_text
#             }
    
#     def generate_domain_map(self, domain: str, document_text: str, project_name: str) -> Dict[str, Any]:
#         """Generate domain map based on the selected domain and document content."""
        
#         prompt = f"""
#         You are an expert in foresight analysis and strategic planning. Based on the project "{project_name}" focusing on the domain "{domain}", 
#         analyze the following document content and create a comprehensive domain map.

#         Document Content:
#         {document_text[:3000]}  # Limit content to avoid token limits

#         Please generate a domain map with the following structure:
#         1. Central Domain (main focus area)
#         2. 5-7 key sub-domains or themes
#         3. Brief description for each sub-domain
#         4. Interconnections between domains

#         Format your response as a JSON object with this structure:
#         {{
#             "central_domain": "Main focus area title",
#             "description": "Brief description of the central domain",
#             "sub_domains": [
#                 {{
#                     "name": "Sub-domain name",
#                     "description": "Description of this sub-domain",
#                     "relevance": "High/Medium/Low"
#                 }}
#             ],
#             "interconnections": ["Brief description of how domains connect"]
#         }}

#         Keep the response focused and practical for foresight analysis.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert foresight analyst specializing in domain mapping and strategic analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate domain map: {str(e)}"}
    
#     def generate_signals(self, domain: str, document_text: str) -> Dict[str, List[Dict]]:
#         """Generate strong and weak signals based on document analysis."""
        
#         prompt = f"""
#         As a foresight expert analyzing the domain "{domain}", examine the following document content and identify:
        
#         1. STRONG SIGNALS: Clear, evident trends or changes that are already happening
#         2. WEAK SIGNALS: Early indicators of potential future changes that might be emerging

#         Document Content:
#         {document_text[:2500]}

#         Please provide 3-4 strong signals and 3-4 weak signals in the following JSON format:
#         {{
#             "strong_signals": [
#                 {{
#                     "title": "Signal title",
#                     "description": "Detailed description of the signal",
#                     "source": "Where this signal can be observed",
#                     "impact": "Potential impact description"
#                 }}
#             ],
#             "weak_signals": [
#                 {{
#                     "title": "Signal title", 
#                     "description": "Detailed description of the signal",
#                     "source": "Source or context",
#                     "potential": "Future potential or implications"
#                 }}
#             ]
#         }}

#         Focus on signals that are relevant to the domain and could impact future scenarios.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert in signal detection and trend analysis for foresight studies. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate signals: {str(e)}"}
    
#     def generate_stirdeeper_analysis(self, domain: str, signals_data: Dict, document_text: str) -> Dict[str, List[str]]:
#         """Generate comprehensive STIRDEEPER analysis based on signals and domain."""
        
#         # Extract and format signals better
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
        
#         # Create comprehensive signal descriptions
#         signal_descriptions = []
#         for signal in strong_signals:
#             title = signal.get('title', 'Unknown')
#             desc = signal.get('description', '')
#             category = signal.get('category', 'General')
#             signal_descriptions.append(f"STRONG: {title} - {desc} (Category: {category})")
        
#         for signal in weak_signals:
#             title = signal.get('title', 'Unknown')
#             desc = signal.get('description', '')
#             category = signal.get('category', 'General')
#             signal_descriptions.append(f"WEAK: {title} - {desc} (Category: {category})")
        
#         # Enhanced prompt with specific instructions
#         prompt = f"""
#         You are conducting a comprehensive STIRDEEPER analysis for the domain: "{domain}"

#         CONTEXT:
#         - Domain: {domain}
#         - Available Signals: {len(signal_descriptions)} signals identified
#         - Document Context Available: {'Yes' if document_text else 'No'}

#         SIGNALS TO ANALYZE:
#         {chr(10).join(signal_descriptions[:15])}

#         DOCUMENT CONTEXT:
#         {document_text[:3000] if document_text else "No document context provided"}

#         TASK: Analyze ALL available information and provide 3-5 relevant factors for EACH STIRDEEPER category. 
#         Even if direct evidence is limited, use logical inference and domain knowledge.

#         STIRDEEPER FRAMEWORK DEFINITIONS:
#         - Social: Cultural trends, social movements, lifestyle changes, community behaviors, social media impact
#         - Technological: Digital innovations, emerging tech, automation, AI, digital transformation, tech adoption
#         - Industry: Sector developments, competitive dynamics, business models, market structure changes
#         - Resources: Human resources, financial resources, natural resources, infrastructure, capabilities
#         - Demographics: Age distribution, population growth, migration patterns, generational changes, diversity
#         - Economics: Economic conditions, funding, revenue models, cost structures, market size, economic policies
#         - Environment: Climate factors, sustainability, environmental regulations, green initiatives, resource scarcity
#         - Political: Government policies, political stability, public sector initiatives, governance changes, regulations
#         - Ethics: Moral considerations, fairness, privacy concerns, social responsibility, ethical dilemmas
#         - Regulatory: Laws, compliance requirements, regulatory frameworks, policy changes, legal constraints

#         INSTRUCTIONS:
#         1. For each category, provide 3-5 specific, actionable factors
#         2. Base factors on signals, document content, and logical domain analysis
#         3. If direct evidence is limited, use reasonable inference
#         4. Make factors specific to the "{domain}" domain
#         5. Ensure NO category is left empty
#         6. Focus on factors that could impact future development

#         REQUIRED JSON FORMAT (ensure ALL categories have factors):
#         {{
#             "Social": ["factor1", "factor2", "factor3", "factor4"],
#             "Technological": ["factor1", "factor2", "factor3", "factor4"],
#             "Industry": ["factor1", "factor2", "factor3", "factor4"],
#             "Resources": ["factor1", "factor2", "factor3", "factor4"],
#             "Demographics": ["factor1", "factor2", "factor3", "factor4"],
#             "Economics": ["factor1", "factor2", "factor3", "factor4"],
#             "Environment": ["factor1", "factor2", "factor3", "factor4"],
#             "Political": ["factor1", "factor2", "factor3", "factor4"],
#             "Ethics": ["factor1", "factor2", "factor3", "factor4"],
#             "Regulatory": ["factor1", "factor2", "factor3", "factor4"]
#         }}

#         CRITICAL: Every category must contain at least 3 factors. Use domain expertise to infer factors even if not explicitly mentioned in signals.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": """You are a senior strategic foresight analyst specializing in STIRDEEPER methodology. 
#                         Your role is to provide comprehensive analysis across all dimensions, ensuring no category is left empty. 
#                         You must use both explicit evidence and reasonable inference based on domain expertise.
#                         Always respond with valid, complete JSON containing factors for all 10 categories."""
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=2000,  # Increased token limit
#                 temperature=0.6  # Balanced creativity and consistency
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             # print(f"Raw STIRDEEPER Response: {response_text}")  # Debug logging
            
#             # Enhanced JSON parsing
#             parsed_result = self._parse_json_response(response_text)
            
#             # Validate and ensure all categories have content
#             stirdeeper_categories = [
#                 "Social", "Technological", "Industry", "Resources", "Demographics",
#                 "Economics", "Environment", "Political", "Ethics", "Regulatory"
#             ]
            
#             # Fill empty categories with generic factors if needed
#             for category in stirdeeper_categories:
#                 if category not in parsed_result or not parsed_result[category]:
#                     parsed_result[category] = [
#                         f"General {category.lower()} considerations for {domain}",
#                         f"Potential {category.lower()} impacts on sector development", 
#                         f"Future {category.lower()} trends affecting {domain}"
#                     ]
            
#             # print(f"Final STIRDEEPER Result: {parsed_result}")  # Debug logging
#             return parsed_result
                    
#         except Exception as e:
#             # print(f"STIRDEEPER Generation Error: {str(e)}")
#             # Return template with placeholder content instead of error
#             return {
#                 "Social": [f"Social factors affecting {domain}", "Community engagement patterns", "Cultural adoption trends"],
#                 "Technological": [f"Technology trends in {domain}", "Digital transformation impacts", "Innovation opportunities"],
#                 "Industry": [f"Industry developments in {domain}", "Market competition dynamics", "Business model evolution"],
#                 "Resources": [f"Resource requirements for {domain}", "Infrastructure needs", "Capability gaps"],
#                 "Demographics": [f"Demographic trends affecting {domain}", "Target population changes", "Generational preferences"],
#                 "Economics": [f"Economic factors in {domain}", "Funding availability", "Cost considerations"],
#                 "Environment": [f"Environmental impact of {domain}", "Sustainability requirements", "Climate considerations"],
#                 "Political": [f"Political factors affecting {domain}", "Government support", "Policy implications"],
#                 "Ethics": [f"Ethical considerations in {domain}", "Social responsibility", "Fair access issues"],
#                 "Regulatory": [f"Regulatory framework for {domain}", "Compliance requirements", "Legal considerations"]
#             }

#     def _parse_json_response(self, response_text: str) -> Dict:
#         """Enhanced JSON parsing with better error handling."""
#         import json
#         import re
        
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except:
#             try:
#                 # Look for JSON in code blocks
#                 json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#                 if json_match:
#                     return json.loads(json_match.group(1))
                
#                 # Look for JSON-like structure without code blocks
#                 json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
#                 if json_match:
#                     return json.loads(json_match.group(0))
                    
#             except Exception as e:
#                 pass
#                 # print(f"JSON parsing error: {e}")
                
#             # Return empty dict if all parsing fails
#             return {}

#     def generate_ai_suggestions(self, domain: str, signals_data: Dict) -> List[Dict]:
#         """Generate AI-powered suggestions for additional signals to consider."""
        
#         existing_signals = []
#         for signal in signals_data.get('strong_signals', []) + signals_data.get('weak_signals', []):
#             existing_signals.append(signal.get('title', ''))
        
#         prompt = f"""
#         Given the domain "{domain}" and the following existing signals, suggest 3-5 additional signals 
#         that should be monitored for comprehensive foresight analysis.

#         Existing Signals:
#         {chr(10).join(existing_signals)}

#         Provide suggestions for signals that:
#         1. Are not already covered
#         2. Are relevant to the domain
#         3. Could significantly impact future scenarios
#         4. Come from different perspectives or sectors

#         Format as JSON:
#         {{
#             "suggestions": [
#                 {{
#                     "title": "Suggested signal title",
#                     "description": "Why this signal is important to monitor",
#                     "category": "Strong/Weak",
#                     "rationale": "Why this wasn't covered in existing signals"
#                 }}
#             ]
#         }}
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in signal detection and strategic foresight analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1000,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             parsed_response = self._parse_json_response(response_text)
            
#             if 'error' in parsed_response:
#                 return [{"error": parsed_response['error'], "raw_response": parsed_response.get('raw_response', '')}]
            
#             return parsed_response.get('suggestions', [])
                
#         except Exception as e:
#             return [{"error": f"Failed to generate suggestions: {str(e)}"}]


# # Utility functions for Streamlit integration
# def get_api_key():
#     """Get Groq API key from environment or user input."""
#     return os.getenv('GROQ_API_KEY', '')

# def initialize_processor():
#     """Initialize the DRI Foresight processor."""
#     api_key = get_api_key()
#     if not api_key:
#         raise ValueError("GROQ_API_KEY environment variable not set")
#     return DRIForesightProcessor(api_key)










# #11-08-2025
# #Canged the STEEPV Analysis instent of stiedeeper analysis
# #add new function generate_futures_triangle for futures triangle

# import os
# from groq import Groq
# import PyPDF2
# import io
# from typing import List, Dict, Any
# import json
# import re

# class DRIForesightProcessor:
#     def __init__(self, groq_api_key: str):
#         """Initialize the DRI Foresight processor with Groq API."""
#         self.client = Groq(api_key=groq_api_key)
#         self.model = "meta-llama/llama-4-scout-17b-16e-instruct"  # Using available model
        
#     def extract_text_from_pdf(self, pdf_file) -> str:
#         """Extract text content from uploaded PDF file."""
#         try:
#             pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file.read()))
#             text = ""
#             for page in pdf_reader.pages:
#                 text += page.extract_text() + "\n"
#             return text.strip()
#         except Exception as e:
#             return f"Error extracting PDF text: {str(e)}"

#     def extract_text_from_file(self, file) -> str:
#         """Extract text content from uploaded file (supports multiple formats)."""
#         try:
#             file_extension = file.name.split('.')[-1].lower()
            
#             if file_extension == 'pdf':
#                 return self.extract_text_from_pdf(file)
#             elif file_extension in ['txt']:
#                 return file.read().decode('utf-8')
#             elif file_extension in ['csv']:
#                 import pandas as pd
#                 df = pd.read_csv(file)
#                 return df.to_string()
#             else:
#                 # For other formats, try to read as text
#                 try:
#                     return file.read().decode('utf-8')
#                 except:
#                     return f"Could not extract text from {file.name}"
#         except Exception as e:
#             return f"Error extracting text from {file.name}: {str(e)}"
    
#     def _parse_json_response(self, response_text: str) -> Dict[str, Any]:
#         """Parse JSON from AI response, handling markdown code blocks."""
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except json.JSONDecodeError:
#             # Try to extract JSON from markdown code blocks
#             json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#             if json_match:
#                 try:
#                     return json.loads(json_match.group(1))
#                 except json.JSONDecodeError:
#                     pass
            
#             # If no valid JSON found, return raw response for debugging
#             return {
#                 "error": "Failed to parse JSON response",
#                 "raw_response": response_text
#             }
    
#     def generate_domain_map(self, domain: str, document_text: str, project_name: str) -> Dict[str, Any]:
#         """Generate domain map based on the selected domain and document content."""
        
#         prompt = f"""
#         You are an expert in foresight analysis and strategic planning. Based on the project "{project_name}" focusing on the domain "{domain}", 
#         analyze the following document content and create a comprehensive domain map.

#         Document Content:
#         {document_text[:3000]}  # Limit content to avoid token limits

#         Please generate a domain map with the following structure:
#         1. Central Domain (main focus area)
#         2. 5-7 key sub-domains or themes
#         3. Brief description for each sub-domain
#         4. Interconnections between domains

#         Format your response as a JSON object with this structure:
#         {{
#             "central_domain": "Main focus area title",
#             "description": "Brief description of the central domain",
#             "sub_domains": [
#                 {{
#                     "name": "Sub-domain name",
#                     "description": "Description of this sub-domain",
#                     "relevance": "High/Medium/Low"
#                 }}
#             ],
#             "interconnections": ["Brief description of how domains connect"]
#         }}

#         Keep the response focused and practical for foresight analysis.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert foresight analyst specializing in domain mapping and strategic analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate domain map: {str(e)}"}
    
#     def generate_signals(self, domain: str, document_text: str) -> Dict[str, List[Dict]]:
#         """Generate strong and weak signals based on document analysis."""
        
#         prompt = f"""
#         As a foresight expert analyzing the domain "{domain}", examine the following document content and identify:
        
#         1. STRONG SIGNALS: Clear, evident trends or changes that are already happening
#         2. WEAK SIGNALS: Early indicators of potential future changes that might be emerging

#         Document Content:
#         {document_text[:2500]}

#         Please provide 3-4 strong signals and 3-4 weak signals in the following JSON format:
#         {{
#             "strong_signals": [
#                 {{
#                     "title": "Signal title",
#                     "description": "Detailed description of the signal",
#                     "source": "Where this signal can be observed",
#                     "impact": "Potential impact description"
#                 }}
#             ],
#             "weak_signals": [
#                 {{
#                     "title": "Signal title", 
#                     "description": "Detailed description of the signal",
#                     "source": "Source or context",
#                     "potential": "Future potential or implications"
#                 }}
#             ]
#         }}

#         Focus on signals that are relevant to the domain and could impact future scenarios.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert in signal detection and trend analysis for foresight studies. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate signals: {str(e)}"}
    
#     def generate_steepv_analysis(self, domain: str, signals_data: Dict, document_text: str) -> Dict[str, List[str]]:
#         """Generate comprehensive STEEPV analysis based on signals and domain."""
        
#         # Extract and format signals better
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
        
#         # Create comprehensive signal descriptions
#         signal_descriptions = []
#         for signal in strong_signals:
#             title = signal.get('title', 'Unknown')
#             desc = signal.get('description', '')
#             category = signal.get('category', 'General')
#             signal_descriptions.append(f"STRONG: {title} - {desc} (Category: {category})")
        
#         for signal in weak_signals:
#             title = signal.get('title', 'Unknown')
#             desc = signal.get('description', '')
#             category = signal.get('category', 'General')
#             signal_descriptions.append(f"WEAK: {title} - {desc} (Category: {category})")
        
#         # Enhanced prompt with specific instructions
#         prompt = f"""
#         You are conducting a comprehensive STEEPV analysis for the domain: "{domain}"

#         CONTEXT:
#         - Domain: {domain}
#         - Available Signals: {len(signal_descriptions)} signals identified
#         - Document Context Available: {'Yes' if document_text else 'No'}

#         SIGNALS TO ANALYZE:
#         {chr(10).join(signal_descriptions[:15])}

#         DOCUMENT CONTEXT:
#         {document_text[:3000] if document_text else "No document context provided"}

#         TASK: Analyze ALL available information and provide 3-5 relevant factors for EACH STEEPV category. 
#         Even if direct evidence is limited, use logical inference and domain knowledge.

#         STEEPV FRAMEWORK DEFINITIONS:
#         - Social: Cultural trends, social movements, lifestyle changes, community behaviors, social media impact
#         - Technological: Digital innovations, emerging tech, automation, AI, digital transformation, tech adoption
#         - Economic: Economic conditions, funding, revenue models, cost structures, market size, economic policies, financial factors
#         - Environmental: Climate factors, sustainability, environmental regulations, green initiatives, resource scarcity
#         - Political: Government policies, political stability, public sector initiatives, governance changes, regulations, legal framework
#         - Values: Ethical considerations, moral frameworks, cultural values, social responsibility, belief systems

#         INSTRUCTIONS:
#         1. For each category, provide 3-5 specific, actionable factors
#         2. Base factors on signals, document content, and logical domain analysis
#         3. If direct evidence is limited, use reasonable inference
#         4. Make factors specific to the "{domain}" domain
#         5. Ensure NO category is left empty
#         6. Focus on factors that could impact future development

#         REQUIRED JSON FORMAT (ensure ALL categories have factors):
#         {{
#             "Social": ["factor1", "factor2", "factor3", "factor4"],
#             "Technological": ["factor1", "factor2", "factor3", "factor4"],
#             "Economic": ["factor1", "factor2", "factor3", "factor4"],
#             "Environmental": ["factor1", "factor2", "factor3", "factor4"],
#             "Political": ["factor1", "factor2", "factor3", "factor4"],
#             "Values": ["factor1", "factor2", "factor3", "factor4"]
#         }}

#         CRITICAL: Every category must contain at least 3 factors.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": """You are a senior strategic foresight analyst specializing in STEEPV methodology. 
#                         Your role is to provide comprehensive analysis across all dimensions, ensuring no category is left empty. 
#                         You must use both explicit evidence and reasonable inference based on domain expertise.
#                         Always respond with valid, complete JSON containing factors for all 10 categories."""
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=2000,  # Increased token limit
#                 temperature=0.6  # Balanced creativity and consistency
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             # print(f"Raw STEEPV Response: {response_text}")  # Debug logging
            
#             # Enhanced JSON parsing
#             parsed_result = self._parse_json_response(response_text)
            
#             # Validate and ensure all categories have content
#             steepv_categories = [
#                 "Social", "Technological", "Economic", "Environmental", "Political", "Values"
#             ]
            
#             # Fill empty categories with generic factors if needed
#             for category in steepv_categories:
#                 if category not in parsed_result or not parsed_result[category]:
#                     parsed_result[category] = [
#                         f"General {category.lower()} considerations for {domain}",
#                         f"Potential {category.lower()} impacts on sector development", 
#                         f"Future {category.lower()} trends affecting {domain}"
#                     ]
            
#             # print(f"Final STEEPV Result: {parsed_result}")  # Debug logging
#             return parsed_result
                    
#         except Exception as e:
#             # print(f"STEEPV Generation Error: {str(e)}")
#             # Return template with placeholder content instead of error
#             return {
#                 "Social": [f"Social factors affecting {domain}", "Community engagement patterns", "Cultural adoption trends"],
#                 "Technological": [f"Technology trends in {domain}", "Digital transformation impacts", "Innovation opportunities"],
#                 "Economic": [f"Economic factors in {domain}", "Funding availability", "Cost considerations"],
#                 "Environmental": [f"Environmental impact of {domain}", "Sustainability requirements", "Climate considerations"],
#                 "Political": [f"Political factors affecting {domain}", "Government support", "Policy implications"],
#                 "Values": [f"Value considerations in {domain}", "Ethical frameworks", "Cultural alignment factors"]
#             }

#     def _parse_json_response(self, response_text: str) -> Dict:
#         """Enhanced JSON parsing with better error handling."""
#         import json
#         import re
        
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except:
#             try:
#                 # Look for JSON in code blocks
#                 json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#                 if json_match:
#                     return json.loads(json_match.group(1))
                
#                 # Look for JSON-like structure without code blocks
#                 json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
#                 if json_match:
#                     return json.loads(json_match.group(0))
                    
#             except Exception as e:
#                 pass
#                 # print(f"JSON parsing error: {e}")
                
#             # Return empty dict if all parsing fails
#             return {}

#     def generate_ai_suggestions(self, domain: str, signals_data: Dict) -> List[Dict]:
#         """Generate AI-powered suggestions for additional signals to consider."""
        
#         existing_signals = []
#         for signal in signals_data.get('strong_signals', []) + signals_data.get('weak_signals', []):
#             existing_signals.append(signal.get('title', ''))
        
#         prompt = f"""
#         Given the domain "{domain}" and the following existing signals, suggest 3-5 additional signals 
#         that should be monitored for comprehensive foresight analysis.

#         Existing Signals:
#         {chr(10).join(existing_signals)}

#         Provide suggestions for signals that:
#         1. Are not already covered
#         2. Are relevant to the domain
#         3. Could significantly impact future scenarios
#         4. Come from different perspectives or sectors

#         Format as JSON:
#         {{
#             "suggestions": [
#                 {{
#                     "title": "Suggested signal title",
#                     "description": "Why this signal is important to monitor",
#                     "category": "Strong/Weak",
#                     "rationale": "Why this wasn't covered in existing signals"
#                 }}
#             ]
#         }}
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in signal detection and strategic foresight analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1000,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             parsed_response = self._parse_json_response(response_text)
            
#             if 'error' in parsed_response:
#                 return [{"error": parsed_response['error'], "raw_response": parsed_response.get('raw_response', '')}]
            
#             return parsed_response.get('suggestions', [])
                
#         except Exception as e:
#             return [{"error": f"Failed to generate suggestions: {str(e)}"}]

#     # def generate_futures_triangle(self, domain: str, signals_data: Dict, steepv_data: Dict) -> Dict[str, Any]:
#     #     """Generate Futures Triangle analysis based on signals and STEEPV data."""
        
#     #     # Extract signals for context
#     #     strong_signals = signals_data.get('strong_signals', [])
#     #     weak_signals = signals_data.get('weak_signals', [])
        
#     #     # Format signals for prompt
#     #     strong_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in strong_signals])
#     #     weak_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in weak_signals])
        
#     #     # Format STEEPV for context
#     #     steepv_text = ""
#     #     for category, factors in steepv_data.items():
#     #         if factors:
#     #             steepv_text += f"\n{category}: {', '.join(factors[:3])}"
        
#     #     prompt = f"""
#     #     As a strategic foresight analyst, create a Futures Triangle analysis for the domain "{domain}".

#     #     Based on the following analysis:

#     #     STRONG SIGNALS:
#     #     {strong_signals_text}

#     #     WEAK SIGNALS:
#     #     {weak_signals_text}

#     #     STEEPV ANALYSIS:
#     #     {steepv_text}

#     #     Generate a Futures Triangle with three forces:

#     #     1. WEIGHT OF THE PAST: Historical constraints, legacy systems, established practices, cultural inertia, and valuable traditions that resist change
#     #     2. PUSH OF THE PRESENT: Current trends, strong signals, driving forces, and momentum that propel change forward
#     #     3. PULL OF THE FUTURE: Future visions, aspirations, weak signals, emerging possibilities, and innovative ideas that attract toward new realities

#     #     Format your response as JSON:
#     #     {{
#     #         "weight_of_past": [
#     #             "constraint or legacy factor 1",
#     #             "constraint or legacy factor 2",
#     #             "constraint or legacy factor 3",
#     #             "constraint or legacy factor 4"
#     #         ],
#     #         "push_of_present": [
#     #             "current trend or driver 1",
#     #             "current trend or driver 2", 
#     #             "current trend or driver 3",
#     #             "current trend or driver 4"
#     #         ],
#     #         "pull_of_future": [
#     #             "future vision or possibility 1",
#     #             "future vision or possibility 2",
#     #             "future vision or possibility 3",
#     #             "future vision or possibility 4"
#     #         ]
#     #     }}

#     #     Ensure each force has 3-4 specific, actionable factors relevant to {domain}.
#     #     """
        
#     #     try:
#     #         chat_completion = self.client.chat.completions.create(
#     #             messages=[
#     #                 {
#     #                     "role": "system",
#     #                     "content": "You are an expert in futures studies and the Futures Triangle methodology. Always respond with valid JSON format."
#     #                 },
#     #                 {"role": "user", "content": prompt}
#     #             ],
#     #             model=self.model,
#     #             max_tokens=1500,
#     #             temperature=0.7
#     #         )
            
#     #         response_text = chat_completion.choices[0].message.content
#     #         return self._parse_json_response(response_text)
                
#     #     except Exception as e:
#     #         return {"error": f"Failed to generate futures triangle: {str(e)}"}

#     def generate_futures_triangle(self, domain: str, signals_data: Dict, steepv_data: Dict) -> Dict[str, Any]:
#         """Generate Futures Triangle analysis based on signals and STEEPV data."""
        
#         # Extract signals for context
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
        
#         # Format signals for prompt
#         strong_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in strong_signals])
#         weak_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in weak_signals])
        
#         # Format STEEPV for context
#         steepv_text = ""
#         for category, factors in steepv_data.items():
#             if factors:
#                 steepv_text += f"\n{category}: {', '.join(factors[:3])}"
        
#         prompt = f"""
#         As a strategic foresight analyst, create a Futures Triangle analysis for the domain "{domain}".

#         Based on the following analysis:

#         STRONG SIGNALS:
#         {strong_signals_text}

#         WEAK SIGNALS:
#         {weak_signals_text}

#         STEEPV ANALYSIS:
#         {steepv_text}

#         Generate a Futures Triangle with three forces, each with subcategories:

#         1. WEIGHT OF THE PAST:
#         - Obstacles & Challenges: Historical constraints, legacy systems, resistance factors
#         - Values to Preserve: Valuable traditions, cultural practices, established successes

#         2. PUSH OF THE PRESENT:
#         - Current Trends: Ongoing developments and momentum
#         - Strong Drivers: Key forces propelling change forward

#         3. PULL OF THE FUTURE:
#         - Future Visions: Aspirational goals and desired outcomes
#         - Emerging Possibilities: New opportunities and innovations

#         Format your response as JSON:
#         {{
#             "weight_of_past": {{
#                 "obstacles_challenges": [
#                     "obstacle or challenge 1",
#                     "obstacle or challenge 2",
#                     "obstacle or challenge 3"
#                 ],
#                 "values_to_preserve": [
#                     "valuable tradition 1",
#                     "valuable tradition 2", 
#                     "valuable tradition 3"
#                 ]
#             }},
#             "push_of_present": {{
#                 "current_trends": [
#                     "current trend 1",
#                     "current trend 2",
#                     "current trend 3"
#                 ],
#                 "strong_drivers": [
#                     "driving force 1",
#                     "driving force 2",
#                     "driving force 3"
#                 ]
#             }},
#             "pull_of_future": {{
#                 "future_visions": [
#                     "future vision 1",
#                     "future vision 2",
#                     "future vision 3"
#                 ],
#                 "emerging_possibilities": [
#                     "emerging possibility 1",
#                     "emerging possibility 2",
#                     "emerging possibility 3"
#                 ]
#             }}
#         }}

#         Ensure each subcategory has 3-4 specific factors relevant to {domain}.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in futures studies and the Futures Triangle methodology. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=2000,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate futures triangle: {str(e)}"}


# # Utility functions for Streamlit integration
# def get_api_key():
#     """Get Groq API key from environment or user input."""
#     return os.getenv('GROQ_API_KEY', '')

# def initialize_processor():
#     """Initialize the DRI Foresight processor."""
#     api_key = get_api_key()
#     if not api_key:
#         raise ValueError("GROQ_API_KEY environment variable not set")
#     return DRIForesightProcessor(api_key)













# # #11-08-2025
# # #want to add Interview Data in phase 1.---it was done , but it was not connect with phase 2. for this we are add new function analyze_interview_data
# # #updated the upload option in phase 1 like add other more option like ppt, word, image.

# import os
# from groq import Groq
# import PyPDF2
# import io
# from typing import List, Dict, Any
# import json
# import re
# from PIL import Image
# import pytesseract
# from docx import Document


# class DRIForesightProcessor:
#     def __init__(self, groq_api_key: str):
#         """Initialize the DRI Foresight processor with Groq API."""
#         self.client = Groq(api_key=groq_api_key)
#         self.model = "meta-llama/llama-4-scout-17b-16e-instruct"  # Using available model
        
#     def extract_text_from_pdf(self, pdf_file) -> str:
#         """Extract text content from uploaded PDF file."""
#         try:
#             pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file.read()))
#             text = ""
#             for page in pdf_reader.pages:
#                 text += page.extract_text() + "\n"
#             return text.strip()
#         except Exception as e:
#             return f"Error extracting PDF text: {str(e)}"

#     def extract_text_from_file(self, file) -> str:
#         """Extract text content from uploaded file (supports multiple formats)."""
#         try:
#             file_extension = file.name.split('.')[-1].lower()
            
#             if file_extension == 'pdf':
#                 return self.extract_text_from_pdf(file)
#             elif file_extension in ['txt']:
#                 return file.read().decode('utf-8')
#             elif file_extension in ['csv']:
#                 import pandas as pd
#                 df = pd.read_csv(file)
#                 return df.to_string()
#             #newly added from this 
#             elif file_extension in ['docx']:
#                 doc = Document(file)
#                 text = ""
#                 for paragraph in doc.paragraphs:
#                     text += paragraph.text + "\n"
#                 return text.strip()

#             elif file_extension in ['doc']:
#                 # For .doc files, you might need python-docx2txt
#                 try:
#                     import docx2txt
#                     return docx2txt.process(file)
#                 except ImportError:
#                     return "docx2txt library required for .doc files"

#             elif file_extension in ['pptx']:
#                 from pptx import Presentation
#                 prs = Presentation(file)
#                 text = ""
#                 for slide in prs.slides:
#                     for shape in slide.shapes:
#                         if hasattr(shape, "text"):
#                             text += shape.text + "\n"
#                 return text.strip()

#             elif file_extension in ['ppt']:
#                 # For .ppt files, you might need additional libraries like python-pptx or comtypes
#                 return "PowerPoint .ppt format requires additional processing"

#             elif file_extension in ['jpg', 'jpeg', 'png', 'bmp', 'gif']:
#                 # OCR for images
#                 image = Image.open(file)
#                 text = pytesseract.image_to_string(image)
#                 return text.strip()
#             #to this 
#             else:
#                 # For other formats, try to read as text
#                 try:
#                     return file.read().decode('utf-8')
#                 except:
#                     return f"Could not extract text from {file.name}"
#         except Exception as e:
#             return f"Error extracting text from {file.name}: {str(e)}"
    
#     def _parse_json_response(self, response_text: str) -> Dict[str, Any]:
#         """Parse JSON from AI response, handling markdown code blocks."""
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except json.JSONDecodeError:
#             # Try to extract JSON from markdown code blocks
#             json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#             if json_match:
#                 try:
#                     return json.loads(json_match.group(1))
#                 except json.JSONDecodeError:
#                     pass
            
#             # If no valid JSON found, return raw response for debugging
#             return {
#                 "error": "Failed to parse JSON response",
#                 "raw_response": response_text
#             }
    
#     def generate_domain_map(self, domain: str, document_text: str, project_name: str) -> Dict[str, Any]:
#         """Generate domain map based on the selected domain and document content."""
        
#         prompt = f"""
#         You are an expert in foresight analysis and strategic planning. Based on the project "{project_name}" focusing on the domain "{domain}", 
#         analyze the following document content and create a comprehensive domain map.

#         Document Content:
#         {document_text[:3000]}  # Limit content to avoid token limits

#         Please generate a domain map with the following structure:
#         1. Central Domain (main focus area)
#         2. 5-7 key sub-domains or themes
#         3. Brief description for each sub-domain
#         4. Interconnections between domains

#         Format your response as a JSON object with this structure:
#         {{
#             "central_domain": "Main focus area title",
#             "description": "Brief description of the central domain",
#             "sub_domains": [
#                 {{
#                     "name": "Sub-domain name",
#                     "description": "Description of this sub-domain",
#                     "relevance": "High/Medium/Low"
#                 }}
#             ],
#             "interconnections": ["Brief description of how domains connect"]
#         }}

#         Keep the response focused and practical for foresight analysis.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert foresight analyst specializing in domain mapping and strategic analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate domain map: {str(e)}"}
    
#     def generate_signals(self, domain: str, document_text: str) -> Dict[str, List[Dict]]:
#         """Generate strong and weak signals based on document analysis."""
        
#         prompt = f"""
#         As a foresight expert analyzing the domain "{domain}", examine the following document content and identify:
        
#         1. STRONG SIGNALS: Clear, evident trends or changes that are already happening
#         2. WEAK SIGNALS: Early indicators of potential future changes that might be emerging

#         Document Content:
#         {document_text[:2500]}

#         Please provide 3-4 strong signals and 3-4 weak signals in the following JSON format:
#         {{
#             "strong_signals": [
#                 {{
#                     "title": "Signal title",
#                     "description": "Detailed description of the signal",
#                     "source": "Where this signal can be observed",
#                     "impact": "Potential impact description"
#                 }}
#             ],
#             "weak_signals": [
#                 {{
#                     "title": "Signal title", 
#                     "description": "Detailed description of the signal",
#                     "source": "Source or context",
#                     "potential": "Future potential or implications"
#                 }}
#             ]
#         }}

#         Focus on signals that are relevant to the domain and could impact future scenarios.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert in signal detection and trend analysis for foresight studies. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate signals: {str(e)}"}
    
#     def generate_steepv_analysis(self, domain: str, signals_data: Dict, document_text: str) -> Dict[str, List[str]]:
#         """Generate comprehensive STEEPV analysis based on signals and domain."""
        
#         # Extract and format signals better
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
        
#         # Create comprehensive signal descriptions
#         signal_descriptions = []
#         for signal in strong_signals:
#             title = signal.get('title', 'Unknown')
#             desc = signal.get('description', '')
#             category = signal.get('category', 'General')
#             signal_descriptions.append(f"STRONG: {title} - {desc} (Category: {category})")
        
#         for signal in weak_signals:
#             title = signal.get('title', 'Unknown')
#             desc = signal.get('description', '')
#             category = signal.get('category', 'General')
#             signal_descriptions.append(f"WEAK: {title} - {desc} (Category: {category})")
        
#         # Enhanced prompt with specific instructions
#         prompt = f"""
#         You are conducting a comprehensive STEEPV analysis for the domain: "{domain}"

#         CONTEXT:
#         - Domain: {domain}
#         - Available Signals: {len(signal_descriptions)} signals identified
#         - Document Context Available: {'Yes' if document_text else 'No'}

#         SIGNALS TO ANALYZE:
#         {chr(10).join(signal_descriptions[:15])}

#         DOCUMENT CONTEXT:
#         {document_text[:3000] if document_text else "No document context provided"}

#         TASK: Analyze ALL available information and provide 3-5 relevant factors for EACH STEEPV category. 
#         Even if direct evidence is limited, use logical inference and domain knowledge.

#         STEEPV FRAMEWORK DEFINITIONS:
#         - Social: Cultural trends, social movements, lifestyle changes, community behaviors, social media impact
#         - Technological: Digital innovations, emerging tech, automation, AI, digital transformation, tech adoption
#         - Economic: Economic conditions, funding, revenue models, cost structures, market size, economic policies, financial factors
#         - Environmental: Climate factors, sustainability, environmental regulations, green initiatives, resource scarcity
#         - Political: Government policies, political stability, public sector initiatives, governance changes, regulations, legal framework
#         - Values: Ethical considerations, moral frameworks, cultural values, social responsibility, belief systems

#         INSTRUCTIONS:
#         1. For each category, provide 3-5 specific, actionable factors
#         2. Base factors on signals, document content, and logical domain analysis
#         3. If direct evidence is limited, use reasonable inference
#         4. Make factors specific to the "{domain}" domain
#         5. Ensure NO category is left empty
#         6. Focus on factors that could impact future development

#         REQUIRED JSON FORMAT (ensure ALL categories have factors):
#         {{
#             "Social": ["factor1", "factor2", "factor3", "factor4"],
#             "Technological": ["factor1", "factor2", "factor3", "factor4"],
#             "Economic": ["factor1", "factor2", "factor3", "factor4"],
#             "Environmental": ["factor1", "factor2", "factor3", "factor4"],
#             "Political": ["factor1", "factor2", "factor3", "factor4"],
#             "Values": ["factor1", "factor2", "factor3", "factor4"]
#         }}

#         CRITICAL: Every category must contain at least 3 factors.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": """You are a senior strategic foresight analyst specializing in STEEPV methodology. 
#                         Your role is to provide comprehensive analysis across all dimensions, ensuring no category is left empty. 
#                         You must use both explicit evidence and reasonable inference based on domain expertise.
#                         Always respond with valid, complete JSON containing factors for all 10 categories."""
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=2000,  # Increased token limit
#                 temperature=0.6  # Balanced creativity and consistency
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             # print(f"Raw STEEPV Response: {response_text}")  # Debug logging
            
#             # Enhanced JSON parsing
#             parsed_result = self._parse_json_response(response_text)
            
#             # Validate and ensure all categories have content
#             steepv_categories = [
#                 "Social", "Technological", "Economic", "Environmental", "Political", "Values"
#             ]
            
#             # Fill empty categories with generic factors if needed
#             for category in steepv_categories:
#                 if category not in parsed_result or not parsed_result[category]:
#                     parsed_result[category] = [
#                         f"General {category.lower()} considerations for {domain}",
#                         f"Potential {category.lower()} impacts on sector development", 
#                         f"Future {category.lower()} trends affecting {domain}"
#                     ]
            
#             # print(f"Final STEEPV Result: {parsed_result}")  # Debug logging
#             return parsed_result
                    
#         except Exception as e:
#             # print(f"STEEPV Generation Error: {str(e)}")
#             # Return template with placeholder content instead of error
#             return {
#                 "Social": [f"Social factors affecting {domain}", "Community engagement patterns", "Cultural adoption trends"],
#                 "Technological": [f"Technology trends in {domain}", "Digital transformation impacts", "Innovation opportunities"],
#                 "Economic": [f"Economic factors in {domain}", "Funding availability", "Cost considerations"],
#                 "Environmental": [f"Environmental impact of {domain}", "Sustainability requirements", "Climate considerations"],
#                 "Political": [f"Political factors affecting {domain}", "Government support", "Policy implications"],
#                 "Values": [f"Value considerations in {domain}", "Ethical frameworks", "Cultural alignment factors"]
#             }

#     def _parse_json_response(self, response_text: str) -> Dict:
#         """Enhanced JSON parsing with better error handling."""
#         import json
#         import re
        
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except:
#             try:
#                 # Look for JSON in code blocks
#                 json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#                 if json_match:
#                     return json.loads(json_match.group(1))
                
#                 # Look for JSON-like structure without code blocks
#                 json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
#                 if json_match:
#                     return json.loads(json_match.group(0))
                    
#             except Exception as e:
#                 pass
#                 # print(f"JSON parsing error: {e}")
                
#             # Return empty dict if all parsing fails
#             return {}

#     def generate_ai_suggestions(self, domain: str, signals_data: Dict) -> List[Dict]:
#         """Generate AI-powered suggestions for additional signals to consider."""
        
#         existing_signals = []
#         for signal in signals_data.get('strong_signals', []) + signals_data.get('weak_signals', []):
#             existing_signals.append(signal.get('title', ''))
        
#         prompt = f"""
#         Given the domain "{domain}" and the following existing signals, suggest 3-5 additional signals 
#         that should be monitored for comprehensive foresight analysis.

#         Existing Signals:
#         {chr(10).join(existing_signals)}

#         Provide suggestions for signals that:
#         1. Are not already covered
#         2. Are relevant to the domain
#         3. Could significantly impact future scenarios
#         4. Come from different perspectives or sectors

#         Format as JSON:
#         {{
#             "suggestions": [
#                 {{
#                     "title": "Suggested signal title",
#                     "description": "Why this signal is important to monitor",
#                     "category": "Strong/Weak",
#                     "rationale": "Why this wasn't covered in existing signals"
#                 }}
#             ]
#         }}
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in signal detection and strategic foresight analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1000,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             parsed_response = self._parse_json_response(response_text)
            
#             if 'error' in parsed_response:
#                 return [{"error": parsed_response['error'], "raw_response": parsed_response.get('raw_response', '')}]
            
#             return parsed_response.get('suggestions', [])
                
#         except Exception as e:
#             return [{"error": f"Failed to generate suggestions: {str(e)}"}]

#     def generate_futures_triangle(self, domain: str, signals_data: Dict, steepv_data: Dict) -> Dict[str, Any]:
#         """Generate Futures Triangle analysis based on signals and STEEPV data."""
        
#         # Extract signals for context
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
        
#         # Format signals for prompt
#         strong_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in strong_signals])
#         weak_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in weak_signals])
        
#         # Format STEEPV for context
#         steepv_text = ""
#         for category, factors in steepv_data.items():
#             if factors:
#                 steepv_text += f"\n{category}: {', '.join(factors[:3])}"
        
#         prompt = f"""
#         As a strategic foresight analyst, create a Futures Triangle analysis for the domain "{domain}".

#         Based on the following analysis:

#         STRONG SIGNALS:
#         {strong_signals_text}

#         WEAK SIGNALS:
#         {weak_signals_text}

#         STEEPV ANALYSIS:
#         {steepv_text}

#         Generate a Futures Triangle with three forces, each with subcategories:

#         1. WEIGHT OF THE PAST:
#         - Obstacles & Challenges: Historical constraints, legacy systems, resistance factors
#         - Values to Preserve: Valuable traditions, cultural practices, established successes

#         2. PUSH OF THE PRESENT:
#         - Current Trends: Ongoing developments and momentum
#         - Strong Drivers: Key forces propelling change forward

#         3. PULL OF THE FUTURE:
#         - Future Visions: Aspirational goals and desired outcomes
#         - Emerging Possibilities: New opportunities and innovations

#         Format your response as JSON:
#         {{
#             "weight_of_past": {{
#                 "obstacles_challenges": [
#                     "obstacle or challenge 1",
#                     "obstacle or challenge 2",
#                     "obstacle or challenge 3"
#                 ],
#                 "values_to_preserve": [
#                     "valuable tradition 1",
#                     "valuable tradition 2", 
#                     "valuable tradition 3"
#                 ]
#             }},
#             "push_of_present": {{
#                 "current_trends": [
#                     "current trend 1",
#                     "current trend 2",
#                     "current trend 3"
#                 ],
#                 "strong_drivers": [
#                     "driving force 1",
#                     "driving force 2",
#                     "driving force 3"
#                 ]
#             }},
#             "pull_of_future": {{
#                 "future_visions": [
#                     "future vision 1",
#                     "future vision 2",
#                     "future vision 3"
#                 ],
#                 "emerging_possibilities": [
#                     "emerging possibility 1",
#                     "emerging possibility 2",
#                     "emerging possibility 3"
#                 ]
#             }}
#         }}

#         Ensure each subcategory has 3-4 specific factors relevant to {domain}.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in futures studies and the Futures Triangle methodology. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=2000,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate futures triangle: {str(e)}"}
    
#     def analyze_interview_data(self, domain: str, interview_text: str) -> Dict[str, Any]:
#         """Analyze interview data to extract challenges, opportunities, and visions."""
        
#         prompt = f"""
#         As an expert analyst, analyze the following interview data for the domain "{domain}".
        
#         Interview Content:
#         {interview_text[:4000]}  # Limit content to avoid token limits
        
#         Extract and categorize the key insights into:
#         1. Top Challenges - main obstacles, problems, or difficulties mentioned
#         2. Key Opportunities - opportunities, potential solutions, or positive developments
#         3. Future Visions - aspirations, goals, or desired future states mentioned
        
#         Format your response as JSON:
#         {{
#             "challenges": [
#                 "challenge 1",
#                 "challenge 2",
#                 "challenge 3",
#                 "challenge 4"
#             ],
#             "opportunities": [
#                 "opportunity 1",
#                 "opportunity 2", 
#                 "opportunity 3",
#                 "opportunity 4"
#             ],
#             "visions": [
#                 "vision 1",
#                 "vision 2",
#                 "vision 3",
#                 "vision 4"
#             ]
#         }}
        
#         Focus on the most significant and frequently mentioned themes.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert qualitative data analyst specializing in interview analysis and thematic extraction. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.6
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to analyze interview data: {str(e)}"}


# # Utility functions for Streamlit integration
# def get_api_key():
#     """Get Groq API key from environment or user input."""
#     return os.getenv('GROQ_API_KEY', '')

# def initialize_processor():
#     """Initialize the DRI Foresight processor."""
#     api_key = get_api_key()
#     if not api_key:
#         raise ValueError("GROQ_API_KEY environment variable not set")
#     return DRIForesightProcessor(api_key)















##12-08-2025
#interview data was passed to strong and week signal and steepv analysis and future triangle

# import os
# from groq import Groq
# import PyPDF2
# import io
# from typing import List, Dict, Any
# import json
# import re
# from PIL import Image
# import pytesseract
# from docx import Document


# class DRIForesightProcessor:
#     def __init__(self, groq_api_key: str):
#         """Initialize the DRI Foresight processor with Groq API."""
#         self.client = Groq(api_key=groq_api_key)
#         self.model = "meta-llama/llama-4-scout-17b-16e-instruct"  # Using available model
        
#     def extract_text_from_pdf(self, pdf_file) -> str:
#         """Extract text content from uploaded PDF file."""
#         try:
#             pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file.read()))
#             text = ""
#             for page in pdf_reader.pages:
#                 text += page.extract_text() + "\n"
#             return text.strip()
#         except Exception as e:
#             return f"Error extracting PDF text: {str(e)}"

#     def extract_text_from_file(self, file) -> str:
#         """Extract text content from uploaded file (supports multiple formats)."""
#         try:
#             file_extension = file.name.split('.')[-1].lower()
            
#             if file_extension == 'pdf':
#                 return self.extract_text_from_pdf(file)
#             elif file_extension in ['txt']:
#                 return file.read().decode('utf-8')
#             elif file_extension in ['csv']:
#                 import pandas as pd
#                 df = pd.read_csv(file)
#                 return df.to_string()
#             #newly added from this 
#             elif file_extension in ['docx']:
#                 doc = Document(file)
#                 text = ""
#                 for paragraph in doc.paragraphs:
#                     text += paragraph.text + "\n"
#                 return text.strip()

#             elif file_extension in ['doc']:
#                 # For .doc files, you might need python-docx2txt
#                 try:
#                     import docx2txt
#                     return docx2txt.process(file)
#                 except ImportError:
#                     return "docx2txt library required for .doc files"

#             elif file_extension in ['pptx']:
#                 from pptx import Presentation
#                 prs = Presentation(file)
#                 text = ""
#                 for slide in prs.slides:
#                     for shape in slide.shapes:
#                         if hasattr(shape, "text"):
#                             text += shape.text + "\n"
#                 return text.strip()

#             elif file_extension in ['ppt']:
#                 # For .ppt files, you might need additional libraries like python-pptx or comtypes
#                 return "PowerPoint .ppt format requires additional processing"

#             elif file_extension in ['jpg', 'jpeg', 'png', 'bmp', 'gif']:
#                 # OCR for images
#                 image = Image.open(file)
#                 text = pytesseract.image_to_string(image)
#                 return text.strip()
#             #to this 
#             else:
#                 # For other formats, try to read as text
#                 try:
#                     return file.read().decode('utf-8')
#                 except:
#                     return f"Could not extract text from {file.name}"
#         except Exception as e:
#             return f"Error extracting text from {file.name}: {str(e)}"
    
#     def _parse_json_response(self, response_text: str) -> Dict[str, Any]:
#         """Parse JSON from AI response, handling markdown code blocks."""
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except json.JSONDecodeError:
#             # Try to extract JSON from markdown code blocks
#             json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#             if json_match:
#                 try:
#                     return json.loads(json_match.group(1))
#                 except json.JSONDecodeError:
#                     pass
            
#             # If no valid JSON found, return raw response for debugging
#             return {
#                 "error": "Failed to parse JSON response",
#                 "raw_response": response_text
#             }
    
#     def generate_domain_map(self, domain: str, document_text: str, project_name: str) -> Dict[str, Any]:
#         """Generate domain map based on the selected domain and document content."""
        
#         prompt = f"""
#         You are an expert in foresight analysis and strategic planning. Based on the project "{project_name}" focusing on the domain "{domain}", 
#         analyze the following document content and create a comprehensive domain map.

#         Document Content:
#         {document_text[:3000]}  # Limit content to avoid token limits

#         Please generate a domain map with the following structure:
#         1. Central Domain (main focus area)
#         2. 5-7 key sub-domains or themes
#         3. Brief description for each sub-domain
#         4. Interconnections between domains

#         Format your response as a JSON object with this structure:
#         {{
#             "central_domain": "Main focus area title",
#             "description": "Brief description of the central domain",
#             "sub_domains": [
#                 {{
#                     "name": "Sub-domain name",
#                     "description": "Description of this sub-domain",
#                     "relevance": "High/Medium/Low"
#                 }}
#             ],
#             "interconnections": ["Brief description of how domains connect"]
#         }}

#         Keep the response focused and practical for foresight analysis.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert foresight analyst specializing in domain mapping and strategic analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate domain map: {str(e)}"}
    
#     def generate_signals(self, domain: str, document_text: str) -> Dict[str, List[Dict]]:
#         """Generate strong and weak signals based on document analysis including interview insights."""
        
#         prompt = f"""
#         As a foresight expert analyzing the domain "{domain}", examine the following comprehensive content including 
#         documents, uploaded signals, and interview data to identify:
        
#         1. STRONG SIGNALS: Clear, evident trends or changes that are already happening
#         2. WEAK SIGNALS: Early indicators of potential future changes that might be emerging

#         Pay special attention to interview insights which may reveal stakeholder perspectives, 
#         challenges, opportunities, and future visions not captured in documents.

#         COMPREHENSIVE CONTENT (Documents + Signals + Interview Data):
#         {document_text[:10000]}

#         Please provide 4-6 strong signals and 4-6 weak signals in the following JSON format:
#         {{
#             "strong_signals": [
#                 {{
#                     "title": "Signal title",
#                     "description": "Detailed description of the signal, include source context (document/interview)",
#                     "source": "Where this signal can be observed (specify if from interview insights)",
#                     "impact": "Potential impact description"
#                 }}
#             ],
#             "weak_signals": [
#                 {{
#                     "title": "Signal title", 
#                     "description": "Detailed description of the signal, include source context (document/interview)",
#                     "source": "Source or context (specify if from interview insights)",
#                     "potential": "Future potential or implications"
#                 }}
#             ]
#         }}

#         IMPORTANT: 
#         - Include signals derived from interview insights where stakeholders mentioned challenges, opportunities, or visions
#         - Focus on signals that are relevant to the domain and could impact future scenarios
#         - Clearly indicate when signals come from interview data vs documents
#         - Synthesize multiple sources where patterns emerge across documents and interviews
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": """You are an expert in signal detection and trend analysis for foresight studies. 
#                         You excel at synthesizing insights from multiple sources including stakeholder interviews, 
#                         documents, and trend data. Always respond with valid JSON format."""
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=2000,  # Increased for interview data
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate signals: {str(e)}"}


#     def generate_steepv_analysis(self, domain: str, signals_data: Dict, document_text: str) -> Dict[str, List[str]]:
#         """Generate comprehensive STEEPV analysis based on signals, domain, and all available context including interviews."""
        
#         # Extract and format signals better
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
        
#         # Handle different signal formats
#         if isinstance(signals_data, dict) and 'raw_response' in signals_data:
#             try:
#                 import json
#                 import re
#                 raw_response = signals_data['raw_response']
#                 json_match = re.search(r'```json\s*(\{.*?\})\s*```', raw_response, re.DOTALL)
#                 if json_match:
#                     parsed_signals = json.loads(json_match.group(1))
#                     strong_signals = parsed_signals.get('strong_signals', [])
#                     weak_signals = parsed_signals.get('weak_signals', [])
#             except:
#                 pass
        
#         # Create comprehensive signal descriptions
#         signal_descriptions = []
#         for signal in strong_signals:
#             if isinstance(signal, dict):
#                 title = signal.get('title', 'Unknown')
#                 desc = signal.get('description', '')
#                 signal_descriptions.append(f"STRONG: {title} - {desc}")
#             else:
#                 signal_descriptions.append(f"STRONG: {signal}")
        
#         for signal in weak_signals:
#             if isinstance(signal, dict):
#                 title = signal.get('title', 'Unknown')
#                 desc = signal.get('description', '')
#                 signal_descriptions.append(f"WEAK: {title} - {desc}")
#             else:
#                 signal_descriptions.append(f"WEAK: {signal}")
        
#         # Enhanced prompt with specific instructions including interview data
#         prompt = f"""
#         You are conducting a comprehensive STEEPV analysis for the domain: "{domain}"

#         CONTEXT:
#         - Domain: {domain}
#         - Available Signals: {len(signal_descriptions)} signals identified
#         - Full Context Available: {'Yes' if document_text else 'No'}

#         SIGNALS TO ANALYZE:
#         {chr(10).join(signal_descriptions[:15])}

#         FULL CONTEXT (including documents, uploaded signals, and interview data):
#         {document_text[:10000] if document_text else "No context provided"}

#         TASK: Analyze ALL available information including interview insights and provide 3-5 relevant factors for EACH STEEPV category. 
#         Pay special attention to interview data which may contain stakeholder perspectives, challenges, and future visions.

#         STEEPV FRAMEWORK DEFINITIONS:
#         - Social: Cultural trends, social movements, lifestyle changes, community behaviors, stakeholder perspectives from interviews
#         - Technological: Digital innovations, emerging tech, automation, AI, tech challenges mentioned in interviews
#         - Economic: Economic conditions, funding, costs, financial challenges and opportunities from interviews
#         - Environmental: Climate factors, sustainability, environmental concerns from stakeholder interviews
#         - Political: Government policies, political factors, governance challenges mentioned in interviews
#         - Values: Ethical considerations, cultural values, stakeholder values and beliefs from interviews

#         INSTRUCTIONS:
#         1. For each category, provide 3-5 specific, actionable factors
#         2. Base factors on signals, document content, interview insights, and logical domain analysis
#         3. Give priority to insights from interview data where available
#         4. Make factors specific to the "{domain}" domain
#         5. Ensure NO category is left empty
#         6. Focus on factors that could impact future development

#         REQUIRED JSON FORMAT:
#         {{
#             "Social": ["factor1", "factor2", "factor3", "factor4"],
#             "Technological": ["factor1", "factor2", "factor3", "factor4"],
#             "Economic": ["factor1", "factor2", "factor3", "factor4"],
#             "Environmental": ["factor1", "factor2", "factor3", "factor4"],
#             "Political": ["factor1", "factor2", "factor3", "factor4"],
#             "Values": ["factor1", "factor2", "factor3", "factor4"]
#         }}

#         CRITICAL: Every category must contain at least 3 factors. Include interview insights where relevant.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": """You are a senior strategic foresight analyst specializing in STEEPV methodology. 
#                         Your role is to provide comprehensive analysis across all dimensions, ensuring no category is left empty. 
#                         You excel at synthesizing multiple data sources including stakeholder interviews, documents, and signals.
#                         Always respond with valid, complete JSON containing factors for all categories."""
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=2500,  # Increased token limit for interview data
#                 temperature=0.6
#             )
            
#             response_text = chat_completion.choices[0].message.content
            
#             # Enhanced JSON parsing
#             parsed_result = self._parse_json_response(response_text)
            
#             # Validate and ensure all categories have content
#             steepv_categories = [
#                 "Social", "Technological", "Economic", "Environmental", "Political", "Values"
#             ]
            
#             # Fill empty categories with generic factors if needed
#             for category in steepv_categories:
#                 if category not in parsed_result or not parsed_result[category]:
#                     parsed_result[category] = [
#                         f"General {category.lower()} considerations for {domain}",
#                         f"Potential {category.lower()} impacts on sector development", 
#                         f"Future {category.lower()} trends affecting {domain}"
#                     ]
            
#             return parsed_result
                    
#         except Exception as e:
#             # Return template with placeholder content instead of error
#             return {
#                 "Social": [f"Social factors affecting {domain}", "Community engagement patterns", "Cultural adoption trends"],
#                 "Technological": [f"Technology trends in {domain}", "Digital transformation impacts", "Innovation opportunities"],
#                 "Economic": [f"Economic factors in {domain}", "Funding availability", "Cost considerations"],
#                 "Environmental": [f"Environmental impact of {domain}", "Sustainability requirements", "Climate considerations"],
#                 "Political": [f"Political factors affecting {domain}", "Government support", "Policy implications"],
#                 "Values": [f"Value considerations in {domain}", "Ethical frameworks", "Cultural alignment factors"]
#             }

#     def _parse_json_response(self, response_text: str) -> Dict:
#         """Enhanced JSON parsing with better error handling."""
#         import json
#         import re
        
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except:
#             try:
#                 # Look for JSON in code blocks
#                 json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#                 if json_match:
#                     return json.loads(json_match.group(1))
                
#                 # Look for JSON-like structure without code blocks
#                 json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
#                 if json_match:
#                     return json.loads(json_match.group(0))
                    
#             except Exception as e:
#                 pass
#                 # print(f"JSON parsing error: {e}")
                
#             # Return empty dict if all parsing fails
#             return {}

#     def generate_ai_suggestions(self, domain: str, signals_data: Dict) -> List[Dict]:
#         """Generate AI-powered suggestions for additional signals to consider."""
        
#         existing_signals = []
#         for signal in signals_data.get('strong_signals', []) + signals_data.get('weak_signals', []):
#             existing_signals.append(signal.get('title', ''))
        
#         prompt = f"""
#         Given the domain "{domain}" and the following existing signals, suggest 3-5 additional signals 
#         that should be monitored for comprehensive foresight analysis.

#         Existing Signals:
#         {chr(10).join(existing_signals)}

#         Provide suggestions for signals that:
#         1. Are not already covered
#         2. Are relevant to the domain
#         3. Could significantly impact future scenarios
#         4. Come from different perspectives or sectors

#         Format as JSON:
#         {{
#             "suggestions": [
#                 {{
#                     "title": "Suggested signal title",
#                     "description": "Why this signal is important to monitor",
#                     "category": "Strong/Weak",
#                     "rationale": "Why this wasn't covered in existing signals"
#                 }}
#             ]
#         }}
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in signal detection and strategic foresight analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1000,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             parsed_response = self._parse_json_response(response_text)
            
#             if 'error' in parsed_response:
#                 return [{"error": parsed_response['error'], "raw_response": parsed_response.get('raw_response', '')}]
            
#             return parsed_response.get('suggestions', [])
                
#         except Exception as e:
#             return [{"error": f"Failed to generate suggestions: {str(e)}"}]

#     def generate_futures_triangle(self, domain: str, signals_data: Dict, steepv_data: Dict, interview_context: str = "") -> Dict[str, Any]:
#         """Generate Futures Triangle analysis based on signals, STEEPV data, and interview context."""
        
#         # Extract signals for context
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
        
#         # Format signals for prompt
#         strong_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in strong_signals])
#         weak_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in weak_signals])
        
#         # Format STEEPV for context
#         steepv_text = ""
#         for category, factors in steepv_data.items():
#             if factors:
#                 steepv_text += f"\n{category}: {', '.join(factors[:3])}"
        
#         # Add interview context to the prompt
#         interview_section = ""
#         if interview_context:
#             interview_section = f"""
            
#             INTERVIEW INSIGHTS:
#             {interview_context[:2000]}  # Limit to avoid token limits
#             """
        
#         prompt = f"""
#         As a strategic foresight analyst, create a Futures Triangle analysis for the domain "{domain}".

#         Based on the following analysis:

#         STRONG SIGNALS:
#         {strong_signals_text}

#         WEAK SIGNALS:
#         {weak_signals_text}

#         STEEPV ANALYSIS:
#         {steepv_text}
#         {interview_section}

#         Generate a Futures Triangle with three forces, each with subcategories:

#         1. WEIGHT OF THE PAST:
#         - Obstacles & Challenges: Historical constraints, legacy systems, resistance factors
#         - Values to Preserve: Valuable traditions, cultural practices, established successes

#         2. PUSH OF THE PRESENT:
#         - Current Trends: Ongoing developments and momentum
#         - Strong Drivers: Key forces propelling change forward

#         3. PULL OF THE FUTURE:
#         - Future Visions: Aspirational goals and desired outcomes
#         - Emerging Possibilities: New opportunities and innovations

#         Format your response as JSON:
#         {{
#             "weight_of_past": {{
#                 "obstacles_challenges": [
#                     "obstacle or challenge 1",
#                     "obstacle or challenge 2",
#                     "obstacle or challenge 3"
#                 ],
#                 "values_to_preserve": [
#                     "valuable tradition 1",
#                     "valuable tradition 2", 
#                     "valuable tradition 3"
#                 ]
#             }},
#             "push_of_present": {{
#                 "current_trends": [
#                     "current trend 1",
#                     "current trend 2",
#                     "current trend 3"
#                 ],
#                 "strong_drivers": [
#                     "driving force 1",
#                     "driving force 2",
#                     "driving force 3"
#                 ]
#             }},
#             "pull_of_future": {{
#                 "future_visions": [
#                     "future vision 1",
#                     "future vision 2",
#                     "future vision 3"
#                 ],
#                 "emerging_possibilities": [
#                     "emerging possibility 1",
#                     "emerging possibility 2",
#                     "emerging possibility 3"
#                 ]
#             }}
#         }}

#         Ensure each subcategory has 3-4 specific factors relevant to {domain}.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in futures studies and the Futures Triangle methodology. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=2000,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate futures triangle: {str(e)}"}
    
#     def analyze_interview_data(self, domain: str, interview_text: str) -> Dict[str, Any]:
#         """Analyze interview data to extract challenges, opportunities, and visions."""
        
#         prompt = f"""
#         As an expert analyst, analyze the following interview data for the domain "{domain}".
        
#         Interview Content:
#         {interview_text[:4000]}  # Limit content to avoid token limits
        
#         Extract and categorize the key insights into:
#         1. Top Challenges - main obstacles, problems, or difficulties mentioned
#         2. Key Opportunities - opportunities, potential solutions, or positive developments
#         3. Future Visions - aspirations, goals, or desired future states mentioned
        
#         Format your response as JSON:
#         {{
#             "challenges": [
#                 "challenge 1",
#                 "challenge 2",
#                 "challenge 3",
#                 "challenge 4"
#             ],
#             "opportunities": [
#                 "opportunity 1",
#                 "opportunity 2", 
#                 "opportunity 3",
#                 "opportunity 4"
#             ],
#             "visions": [
#                 "vision 1",
#                 "vision 2",
#                 "vision 3",
#                 "vision 4"
#             ]
#         }}
        
#         Focus on the most significant and frequently mentioned themes.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert qualitative data analyst specializing in interview analysis and thematic extraction. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.6
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to analyze interview data: {str(e)}"}


# # Utility functions for Streamlit integration
# def get_api_key():
#     """Get Groq API key from environment or user input."""
#     return os.getenv('GROQ_API_KEY', '')

# def initialize_processor():
#     """Initialize the DRI Foresight processor."""
#     api_key = get_api_key()
#     if not api_key:
#         raise ValueError("GROQ_API_KEY environment variable not set")
#     return DRIForesightProcessor(api_key)












#13-08-2025
#as of now ok

import os
from groq import Groq
import PyPDF2
import io
from typing import List, Dict, Any
import json
import re
from PIL import Image
import pytesseract
from docx import Document


class DRIForesightProcessor:
    def __init__(self, groq_api_key: str):
        """Initialize the DRI Foresight processor with Groq API."""
        self.client = Groq(api_key=groq_api_key)
        self.model = "meta-llama/llama-4-scout-17b-16e-instruct"  # Using available model
        
    def extract_text_from_pdf(self, pdf_file) -> str:
        """Extract text content from uploaded PDF file."""
        try:
            pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file.read()))
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text.strip()
        except Exception as e:
            return f"Error extracting PDF text: {str(e)}"

    def extract_text_from_file(self, file) -> str:
        """Extract text content from uploaded file (supports multiple formats)."""
        try:
            file_extension = file.name.split('.')[-1].lower()
            
            if file_extension == 'pdf':
                return self.extract_text_from_pdf(file)
            elif file_extension in ['txt']:
                return file.read().decode('utf-8')
            elif file_extension in ['csv']:
                import pandas as pd
                df = pd.read_csv(file)
                return df.to_string()
            #newly added from this 
            elif file_extension in ['docx']:
                doc = Document(file)
                text = ""
                for paragraph in doc.paragraphs:
                    text += paragraph.text + "\n"
                return text.strip()

            elif file_extension in ['doc']:
                # For .doc files, you might need python-docx2txt
                try:
                    import docx2txt
                    return docx2txt.process(file)
                except ImportError:
                    return "docx2txt library required for .doc files"

            elif file_extension in ['pptx']:
                from pptx import Presentation
                prs = Presentation(file)
                text = ""
                for slide in prs.slides:
                    for shape in slide.shapes:
                        if hasattr(shape, "text"):
                            text += shape.text + "\n"
                return text.strip()

            elif file_extension in ['ppt']:
                # For .ppt files, you might need additional libraries like python-pptx or comtypes
                return "PowerPoint .ppt format requires additional processing"

            elif file_extension in ['jpg', 'jpeg', 'png', 'bmp', 'gif']:
                # OCR for images
                image = Image.open(file)
                text = pytesseract.image_to_string(image)
                return text.strip()
            #to this 
            else:
                # For other formats, try to read as text
                try:
                    return file.read().decode('utf-8')
                except:
                    return f"Could not extract text from {file.name}"
        except Exception as e:
            return f"Error extracting text from {file.name}: {str(e)}"
    
    def _parse_json_response(self, response_text: str) -> Dict[str, Any]:
        """Parse JSON from AI response, handling markdown code blocks."""
        try:
            # First try direct JSON parsing
            return json.loads(response_text)
        except json.JSONDecodeError:
            # Try to extract JSON from markdown code blocks
            json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
            if json_match:
                try:
                    return json.loads(json_match.group(1))
                except json.JSONDecodeError:
                    pass
            
            # If no valid JSON found, return raw response for debugging
            return {
                "error": "Failed to parse JSON response",
                "raw_response": response_text
            }
    
    def generate_domain_map(self, domain: str, document_text: str, project_name: str) -> Dict[str, Any]:
        """Generate domain map based on the selected domain and document content."""
        
        prompt = f"""
        You are an expert in foresight analysis and strategic planning. Based on the project "{project_name}" focusing on the domain "{domain}", 
        analyze the following document content and create a comprehensive domain map.

        Document Content:
        {document_text[:3000]}  # Limit content to avoid token limits

        Please generate a domain map with the following structure:
        1. Central Domain (main focus area)
        2. 5-7 key sub-domains or themes
        3. Brief description for each sub-domain
        4. Interconnections between domains

        Format your response as a JSON object with this structure:
        {{
            "central_domain": "Main focus area title",
            "description": "Brief description of the central domain",
            "sub_domains": [
                {{
                    "name": "Sub-domain name",
                    "description": "Description of this sub-domain",
                    "relevance": "High/Medium/Low"
                }}
            ],
            "interconnections": ["Brief description of how domains connect"]
        }}

        Keep the response focused and practical for foresight analysis.
        """
        
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system", 
                        "content": "You are an expert foresight analyst specializing in domain mapping and strategic analysis. Always respond with valid JSON format."
                    },
                    {"role": "user", "content": prompt}
                ],
                model=self.model,
                max_tokens=1500,
                temperature=0.7
            )
            
            response_text = chat_completion.choices[0].message.content
            return self._parse_json_response(response_text)
                
        except Exception as e:
            return {"error": f"Failed to generate domain map: {str(e)}"}
    
    def generate_signals(self, domain: str, document_text: str) -> Dict[str, List[Dict]]:
        """Generate strong and weak signals based on document analysis including interview insights."""
        
        prompt = f"""
        As a foresight expert analyzing the domain "{domain}", examine the following comprehensive content including 
        documents, uploaded signals, and interview data to identify:
        
        1. STRONG SIGNALS: Clear, evident trends or changes that are already happening
        2. WEAK SIGNALS: Early indicators of potential future changes that might be emerging

        Pay special attention to interview insights which may reveal stakeholder perspectives, 
        challenges, opportunities, and future visions not captured in documents.

        COMPREHENSIVE CONTENT (Documents + Signals + Interview Data):
        {document_text[:10000]}

        Please provide 4-6 strong signals and 4-6 weak signals in the following JSON format:
        {{
            "strong_signals": [
                {{
                    "title": "Signal title",
                    "description": "Detailed description of the signal, include source context (document/interview)",
                    "source": "Where this signal can be observed (specify if from interview insights)",
                    "impact": "Potential impact description"
                }}
            ],
            "weak_signals": [
                {{
                    "title": "Signal title", 
                    "description": "Detailed description of the signal, include source context (document/interview)",
                    "source": "Source or context (specify if from interview insights)",
                    "potential": "Future potential or implications"
                }}
            ]
        }}

        IMPORTANT: 
        - Include signals derived from interview insights where stakeholders mentioned challenges, opportunities, or visions
        - Focus on signals that are relevant to the domain and could impact future scenarios
        - Clearly indicate when signals come from interview data vs documents
        - Synthesize multiple sources where patterns emerge across documents and interviews
        """
        
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system", 
                        "content": """You are an expert in signal detection and trend analysis for foresight studies. 
                        You excel at synthesizing insights from multiple sources including stakeholder interviews, 
                        documents, and trend data. Always respond with valid JSON format."""
                    },
                    {"role": "user", "content": prompt}
                ],
                model=self.model,
                max_tokens=2000,  # Increased for interview data
                temperature=0.8
            )
            
            response_text = chat_completion.choices[0].message.content
            return self._parse_json_response(response_text)
                
        except Exception as e:
            return {"error": f"Failed to generate signals: {str(e)}"}


    def generate_steepv_analysis(self, domain: str, signals_data: Dict, document_text: str) -> Dict[str, List[str]]:
        """Generate comprehensive STEEPV analysis based on signals, domain, and all available context including interviews."""
        
        # Extract and format signals better
        strong_signals = signals_data.get('strong_signals', [])
        weak_signals = signals_data.get('weak_signals', [])
        
        # Handle different signal formats
        if isinstance(signals_data, dict) and 'raw_response' in signals_data:
            try:
                import json
                import re
                raw_response = signals_data['raw_response']
                json_match = re.search(r'```json\s*(\{.*?\})\s*```', raw_response, re.DOTALL)
                if json_match:
                    parsed_signals = json.loads(json_match.group(1))
                    strong_signals = parsed_signals.get('strong_signals', [])
                    weak_signals = parsed_signals.get('weak_signals', [])
            except:
                pass
        
        # Create comprehensive signal descriptions
        signal_descriptions = []
        for signal in strong_signals:
            if isinstance(signal, dict):
                title = signal.get('title', 'Unknown')
                desc = signal.get('description', '')
                signal_descriptions.append(f"STRONG: {title} - {desc}")
            else:
                signal_descriptions.append(f"STRONG: {signal}")
        
        for signal in weak_signals:
            if isinstance(signal, dict):
                title = signal.get('title', 'Unknown')
                desc = signal.get('description', '')
                signal_descriptions.append(f"WEAK: {title} - {desc}")
            else:
                signal_descriptions.append(f"WEAK: {signal}")
        
        # Enhanced prompt with specific instructions including interview data
        prompt = f"""
        You are conducting a comprehensive STEEPV analysis for the domain: "{domain}"

        CONTEXT:
        - Domain: {domain}
        - Available Signals: {len(signal_descriptions)} signals identified
        - Full Context Available: {'Yes' if document_text else 'No'}

        SIGNALS TO ANALYZE:
        {chr(10).join(signal_descriptions[:15])}

        FULL CONTEXT (including documents, uploaded signals, and interview data):
        {document_text[:10000] if document_text else "No context provided"}

        TASK: Analyze ALL available information including interview insights and provide 3-5 relevant factors for EACH STEEPV category. 
        Pay special attention to interview data which may contain stakeholder perspectives, challenges, and future visions.

        STEEPV FRAMEWORK DEFINITIONS:
        - Social: Cultural trends, social movements, lifestyle changes, community behaviors, stakeholder perspectives from interviews
        - Technological: Digital innovations, emerging tech, automation, AI, tech challenges mentioned in interviews
        - Economic: Economic conditions, funding, costs, financial challenges and opportunities from interviews
        - Environmental: Climate factors, sustainability, environmental concerns from stakeholder interviews
        - Political: Government policies, political factors, governance challenges mentioned in interviews
        - Values: Ethical considerations, cultural values, stakeholder values and beliefs from interviews

        INSTRUCTIONS:
        1. For each category, provide 3-5 specific, actionable factors
        2. Base factors on signals, document content, interview insights, and logical domain analysis
        3. Give priority to insights from interview data where available
        4. Make factors specific to the "{domain}" domain
        5. Ensure NO category is left empty
        6. Focus on factors that could impact future development

        REQUIRED JSON FORMAT:
        {{
            "Social": ["factor1", "factor2", "factor3", "factor4"],
            "Technological": ["factor1", "factor2", "factor3", "factor4"],
            "Economic": ["factor1", "factor2", "factor3", "factor4"],
            "Environmental": ["factor1", "factor2", "factor3", "factor4"],
            "Political": ["factor1", "factor2", "factor3", "factor4"],
            "Values": ["factor1", "factor2", "factor3", "factor4"]
        }}

        CRITICAL: Every category must contain at least 3 factors. Include interview insights where relevant.
        """
        
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": """You are a senior strategic foresight analyst specializing in STEEPV methodology. 
                        Your role is to provide comprehensive analysis across all dimensions, ensuring no category is left empty. 
                        You excel at synthesizing multiple data sources including stakeholder interviews, documents, and signals.
                        Always respond with valid, complete JSON containing factors for all categories."""
                    },
                    {"role": "user", "content": prompt}
                ],
                model=self.model,
                max_tokens=2500,  # Increased token limit for interview data
                temperature=0.6
            )
            
            response_text = chat_completion.choices[0].message.content
            
            # Enhanced JSON parsing
            parsed_result = self._parse_json_response(response_text)
            
            # Validate and ensure all categories have content
            steepv_categories = [
                "Social", "Technological", "Economic", "Environmental", "Political", "Values"
            ]
            
            # Fill empty categories with generic factors if needed
            for category in steepv_categories:
                if category not in parsed_result or not parsed_result[category]:
                    parsed_result[category] = [
                        f"General {category.lower()} considerations for {domain}",
                        f"Potential {category.lower()} impacts on sector development", 
                        f"Future {category.lower()} trends affecting {domain}"
                    ]
            
            return parsed_result
                    
        except Exception as e:
            # Return template with placeholder content instead of error
            return {
                "Social": [f"Social factors affecting {domain}", "Community engagement patterns", "Cultural adoption trends"],
                "Technological": [f"Technology trends in {domain}", "Digital transformation impacts", "Innovation opportunities"],
                "Economic": [f"Economic factors in {domain}", "Funding availability", "Cost considerations"],
                "Environmental": [f"Environmental impact of {domain}", "Sustainability requirements", "Climate considerations"],
                "Political": [f"Political factors affecting {domain}", "Government support", "Policy implications"],
                "Values": [f"Value considerations in {domain}", "Ethical frameworks", "Cultural alignment factors"]
            }

    def _parse_json_response(self, response_text: str) -> Dict:
        """Enhanced JSON parsing with better error handling."""
        import json
        import re
        
        try:
            # First try direct JSON parsing
            return json.loads(response_text)
        except:
            try:
                # Look for JSON in code blocks
                json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
                if json_match:
                    return json.loads(json_match.group(1))
                
                # Look for JSON-like structure without code blocks
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    return json.loads(json_match.group(0))
                    
            except Exception as e:
                pass
                # print(f"JSON parsing error: {e}")
                
            # Return empty dict if all parsing fails
            return {}

    def generate_ai_suggestions(self, domain: str, signals_data: Dict) -> List[Dict]:
        """Generate AI-powered suggestions for additional signals to consider."""
        
        existing_signals = []
        for signal in signals_data.get('strong_signals', []) + signals_data.get('weak_signals', []):
            existing_signals.append(signal.get('title', ''))
        
        prompt = f"""
        Given the domain "{domain}" and the following existing signals, suggest 3-5 additional signals 
        that should be monitored for comprehensive foresight analysis.

        Existing Signals:
        {chr(10).join(existing_signals)}

        Provide suggestions for signals that:
        1. Are not already covered
        2. Are relevant to the domain
        3. Could significantly impact future scenarios
        4. Come from different perspectives or sectors

        Format as JSON:
        {{
            "suggestions": [
                {{
                    "title": "Suggested signal title",
                    "description": "Why this signal is important to monitor",
                    "category": "Strong/Weak",
                    "rationale": "Why this wasn't covered in existing signals"
                }}
            ]
        }}
        """
        
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert in signal detection and strategic foresight analysis. Always respond with valid JSON format."
                    },
                    {"role": "user", "content": prompt}
                ],
                model=self.model,
                max_tokens=1000,
                temperature=0.8
            )
            
            response_text = chat_completion.choices[0].message.content
            parsed_response = self._parse_json_response(response_text)
            
            if 'error' in parsed_response:
                return [{"error": parsed_response['error'], "raw_response": parsed_response.get('raw_response', '')}]
            
            return parsed_response.get('suggestions', [])
                
        except Exception as e:
            return [{"error": f"Failed to generate suggestions: {str(e)}"}]

    def generate_futures_triangle(self, domain: str, signals_data: Dict, steepv_data: Dict, interview_context: str = "") -> Dict[str, Any]:
        """Generate Futures Triangle analysis based on signals, STEEPV data, and interview context."""
        
        # Extract signals for context
        strong_signals = signals_data.get('strong_signals', [])
        weak_signals = signals_data.get('weak_signals', [])
        
        # Format signals for prompt
        strong_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in strong_signals])
        weak_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in weak_signals])
        
        # Format STEEPV for context
        steepv_text = ""
        for category, factors in steepv_data.items():
            if factors:
                steepv_text += f"\n{category}: {', '.join(factors[:3])}"
        
        # Add interview context to the prompt
        interview_section = ""
        if interview_context:
            interview_section = f"""
            
            INTERVIEW INSIGHTS:
            {interview_context[:2000]}  # Limit to avoid token limits
            """
        
        prompt = f"""
        As a strategic foresight analyst, create a Futures Triangle analysis for the domain "{domain}".

        Based on the following analysis:

        STRONG SIGNALS:
        {strong_signals_text}

        WEAK SIGNALS:
        {weak_signals_text}

        STEEPV ANALYSIS:
        {steepv_text}
        {interview_section}

        Generate a Futures Triangle with three forces, each with subcategories:

        1. WEIGHT OF THE PAST:
        - Obstacles & Challenges: Historical constraints, legacy systems, resistance factors
        - Values to Preserve: Valuable traditions, cultural practices, established successes

        2. PUSH OF THE PRESENT:
        - Current Trends: Ongoing developments and momentum
        - Strong Drivers: Key forces propelling change forward

        3. PULL OF THE FUTURE:
        - Future Visions: Aspirational goals and desired outcomes
        - Emerging Possibilities: New opportunities and innovations

        Format your response as JSON:
        {{
            "weight_of_past": {{
                "obstacles_challenges": [
                    "obstacle or challenge 1",
                    "obstacle or challenge 2",
                    "obstacle or challenge 3"
                ],
                "values_to_preserve": [
                    "valuable tradition 1",
                    "valuable tradition 2", 
                    "valuable tradition 3"
                ]
            }},
            "push_of_present": {{
                "current_trends": [
                    "current trend 1",
                    "current trend 2",
                    "current trend 3"
                ],
                "strong_drivers": [
                    "driving force 1",
                    "driving force 2",
                    "driving force 3"
                ]
            }},
            "pull_of_future": {{
                "future_visions": [
                    "future vision 1",
                    "future vision 2",
                    "future vision 3"
                ],
                "emerging_possibilities": [
                    "emerging possibility 1",
                    "emerging possibility 2",
                    "emerging possibility 3"
                ]
            }}
        }}

        Ensure each subcategory has 3-4 specific factors relevant to {domain}.
        """
        
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert in futures studies and the Futures Triangle methodology. Always respond with valid JSON format."
                    },
                    {"role": "user", "content": prompt}
                ],
                model=self.model,
                max_tokens=2000,
                temperature=0.7
            )
            
            response_text = chat_completion.choices[0].message.content
            return self._parse_json_response(response_text)
                
        except Exception as e:
            return {"error": f"Failed to generate futures triangle: {str(e)}"}
    
    def analyze_interview_data(self, domain: str, interview_text: str) -> Dict[str, Any]:
        """Analyze interview data to extract challenges, opportunities, and visions."""
        
        prompt = f"""
        As an expert analyst, analyze the following interview data for the domain "{domain}".
        
        Interview Content:
        {interview_text[:4000]}  # Limit content to avoid token limits
        
        Extract and categorize the key insights into:
        1. Top Challenges - main obstacles, problems, or difficulties mentioned
        2. Key Opportunities - opportunities, potential solutions, or positive developments
        3. Future Visions - aspirations, goals, or desired future states mentioned
        
        Format your response as JSON:
        {{
            "challenges": [
                "challenge 1",
                "challenge 2",
                "challenge 3",
                "challenge 4"
            ],
            "opportunities": [
                "opportunity 1",
                "opportunity 2", 
                "opportunity 3",
                "opportunity 4"
            ],
            "visions": [
                "vision 1",
                "vision 2",
                "vision 3",
                "vision 4"
            ]
        }}
        
        Focus on the most significant and frequently mentioned themes.
        """
        
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert qualitative data analyst specializing in interview analysis and thematic extraction. Always respond with valid JSON format."
                    },
                    {"role": "user", "content": prompt}
                ],
                model=self.model,
                max_tokens=1500,
                temperature=0.6
            )
            
            response_text = chat_completion.choices[0].message.content
            return self._parse_json_response(response_text)
                
        except Exception as e:
            return {"error": f"Failed to analyze interview data: {str(e)}"}


# Utility functions for Streamlit integration
def get_api_key():
    """Get Groq API key from environment or user input."""
    return os.getenv('GROQ_API_KEY', '')

def initialize_processor():
    """Initialize the DRI Foresight processor."""
    api_key = get_api_key()
    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable not set")
    return DRIForesightProcessor(api_key)



















































#it was working but not conformed
# # #12-08-2025
# # #trying to connect the interview data with strong and week signal

# import os
# from groq import Groq
# import PyPDF2
# import io
# from typing import List, Dict, Any
# import json
# import re
# from PIL import Image
# import pytesseract
# from docx import Document


# class DRIForesightProcessor:
#     def __init__(self, groq_api_key: str):
#         """Initialize the DRI Foresight processor with Groq API."""
#         self.client = Groq(api_key=groq_api_key)
#         self.model = "meta-llama/llama-4-scout-17b-16e-instruct"  # Using available model
        
#     def extract_text_from_pdf(self, pdf_file) -> str:
#         """Extract text content from uploaded PDF file."""
#         try:
#             pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file.read()))
#             text = ""
#             for page in pdf_reader.pages:
#                 text += page.extract_text() + "\n"
#             return text.strip()
#         except Exception as e:
#             return f"Error extracting PDF text: {str(e)}"

#     def extract_text_from_file(self, file) -> str:
#         """Extract text content from uploaded file (supports multiple formats)."""
#         try:
#             file_extension = file.name.split('.')[-1].lower()
            
#             if file_extension == 'pdf':
#                 return self.extract_text_from_pdf(file)
#             elif file_extension in ['txt']:
#                 return file.read().decode('utf-8')
#             elif file_extension in ['csv']:
#                 import pandas as pd
#                 df = pd.read_csv(file)
#                 return df.to_string()
#             #newly added from this 
#             elif file_extension in ['docx']:
#                 doc = Document(file)
#                 text = ""
#                 for paragraph in doc.paragraphs:
#                     text += paragraph.text + "\n"
#                 return text.strip()

#             elif file_extension in ['doc']:
#                 # For .doc files, you might need python-docx2txt
#                 try:
#                     import docx2txt
#                     return docx2txt.process(file)
#                 except ImportError:
#                     return "docx2txt library required for .doc files"

#             elif file_extension in ['pptx']:
#                 from pptx import Presentation
#                 prs = Presentation(file)
#                 text = ""
#                 for slide in prs.slides:
#                     for shape in slide.shapes:
#                         if hasattr(shape, "text"):
#                             text += shape.text + "\n"
#                 return text.strip()

#             elif file_extension in ['ppt']:
#                 # For .ppt files, you might need additional libraries like python-pptx or comtypes
#                 return "PowerPoint .ppt format requires additional processing"

#             elif file_extension in ['jpg', 'jpeg', 'png', 'bmp', 'gif']:
#                 # OCR for images
#                 image = Image.open(file)
#                 text = pytesseract.image_to_string(image)
#                 return text.strip()
#             #to this 
#             else:
#                 # For other formats, try to read as text
#                 try:
#                     return file.read().decode('utf-8')
#                 except:
#                     return f"Could not extract text from {file.name}"
#         except Exception as e:
#             return f"Error extracting text from {file.name}: {str(e)}"
    
#     def _parse_json_response(self, response_text: str) -> Dict[str, Any]:
#         """Parse JSON from AI response, handling markdown code blocks."""
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except json.JSONDecodeError:
#             # Try to extract JSON from markdown code blocks
#             json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#             if json_match:
#                 try:
#                     return json.loads(json_match.group(1))
#                 except json.JSONDecodeError:
#                     pass
            
#             # If no valid JSON found, return raw response for debugging
#             return {
#                 "error": "Failed to parse JSON response",
#                 "raw_response": response_text
#             }
    
#     def generate_domain_map(self, domain: str, document_text: str, project_name: str) -> Dict[str, Any]:
#         """Generate domain map based on the selected domain and document content."""
        
#         prompt = f"""
#         You are an expert in foresight analysis and strategic planning. Based on the project "{project_name}" focusing on the domain "{domain}", 
#         analyze the following document content and create a comprehensive domain map.

#         Document Content:
#         {document_text[:3000]}  # Limit content to avoid token limits

#         Please generate a domain map with the following structure:
#         1. Central Domain (main focus area)
#         2. 5-7 key sub-domains or themes
#         3. Brief description for each sub-domain
#         4. Interconnections between domains

#         Format your response as a JSON object with this structure:
#         {{
#             "central_domain": "Main focus area title",
#             "description": "Brief description of the central domain",
#             "sub_domains": [
#                 {{
#                     "name": "Sub-domain name",
#                     "description": "Description of this sub-domain",
#                     "relevance": "High/Medium/Low"
#                 }}
#             ],
#             "interconnections": ["Brief description of how domains connect"]
#         }}

#         Keep the response focused and practical for foresight analysis.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert foresight analyst specializing in domain mapping and strategic analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate domain map: {str(e)}"}
    
#     # def generate_signals(self, domain: str, document_text: str) -> Dict[str, List[Dict]]:
#     #     """Generate strong and weak signals based on document analysis."""
        
#     #     prompt = f"""
#     #     As a foresight expert analyzing the domain "{domain}", examine the following document content and identify:
        
#     #     1. STRONG SIGNALS: Clear, evident trends or changes that are already happening
#     #     2. WEAK SIGNALS: Early indicators of potential future changes that might be emerging

#     #     Document Content:
#     #     {document_text[:2500]}

#     #     Please provide 3-4 strong signals and 3-4 weak signals in the following JSON format:
#     #     {{
#     #         "strong_signals": [
#     #             {{
#     #                 "title": "Signal title",
#     #                 "description": "Detailed description of the signal",
#     #                 "source": "Where this signal can be observed",
#     #                 "impact": "Potential impact description"
#     #             }}
#     #         ],
#     #         "weak_signals": [
#     #             {{
#     #                 "title": "Signal title", 
#     #                 "description": "Detailed description of the signal",
#     #                 "source": "Source or context",
#     #                 "potential": "Future potential or implications"
#     #             }}
#     #         ]
#     #     }}

#     #     Focus on signals that are relevant to the domain and could impact future scenarios.
#     #     """
        
#     #     try:
#     #         chat_completion = self.client.chat.completions.create(
#     #             messages=[
#     #                 {
#     #                     "role": "system", 
#     #                     "content": "You are an expert in signal detection and trend analysis for foresight studies. Always respond with valid JSON format."
#     #                 },
#     #                 {"role": "user", "content": prompt}
#     #             ],
#     #             model=self.model,
#     #             max_tokens=1500,
#     #             temperature=0.8
#     #         )
            
#     #         response_text = chat_completion.choices[0].message.content
#     #         return self._parse_json_response(response_text)
                
#     #     except Exception as e:
#     #         return {"error": f"Failed to generate signals: {str(e)}"}

    
#     def generate_signals(self, domain: str, document_text: str, interview_insights: Dict = None) -> Dict[str, List[Dict]]:
#         """Generate strong and weak signals based on document analysis and interview insights."""
        
#         # Format interview insights summary if available
#         interview_summary_context = ""
#         if interview_insights and not interview_insights.get('error'):
#             challenges = interview_insights.get('challenges', [])
#             opportunities = interview_insights.get('opportunities', [])
#             visions = interview_insights.get('visions', [])
            
#             interview_summary_context = f"""
            
#             INTERVIEW INSIGHTS SUMMARY:
#             Key Challenges: {', '.join(challenges[:4])}
#             Key Opportunities: {', '.join(opportunities[:4])}
#             Future Visions: {', '.join(visions[:4])}
            
#             Note: Full interview details are included in the document content above.
#             Use both the detailed interview content AND this summary for comprehensive signal identification.
#             """
        
#         prompt = f"""
#         As a foresight expert analyzing the domain "{domain}", examine the following content and identify:
        
#         1. STRONG SIGNALS: Clear, evident trends or changes that are already happening
#         2. WEAK SIGNALS: Early indicators of potential future changes that might be emerging

#         Document Content (includes full interview transcripts if available):
#         {document_text[:4000]}  # Increased limit to include more interview content
#         {interview_summary_context}

#         INSTRUCTIONS:
#         - Use ALL content: documents, full interview transcripts, AND interview summary
#         - Look for specific quotes, examples, and detailed insights from interviews
#         - Interview challenges may reveal strong signals of current problems or weak signals of emerging resistance
#         - Interview opportunities may indicate strong signals of current adoption or weak signals of future potential
#         - Interview visions may suggest weak signals of emerging possibilities
#         - Ensure signals are grounded in evidence from the sources provided

#         Please provide 3-4 strong signals and 3-4 weak signals in the following JSON format:
#         {{
#             "strong_signals": [
#                 {{
#                     "title": "Signal title",
#                     "description": "Detailed description of the signal",
#                     "source": "Specific source (document/interview/both)",
#                     "impact": "Potential impact description"
#                 }}
#             ],
#             "weak_signals": [
#                 {{
#                     "title": "Signal title", 
#                     "description": "Detailed description of the signal",
#                     "source": "Specific source (document/interview/both)",
#                     "potential": "Future potential or implications"
#                 }}
#             ]
#         }}

#         Focus on signals that are relevant to the domain and could impact future scenarios.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system", 
#                         "content": "You are an expert in signal detection and trend analysis for foresight studies. Always respond with valid JSON format. Analyze both detailed content and summarized insights effectively."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate signals: {str(e)}"}


#     # def generate_steepv_analysis(self, domain: str, signals_data: Dict, document_text: str) -> Dict[str, List[str]]:
#     #     """Generate comprehensive STEEPV analysis based on signals and domain."""
        
#     #     # Extract and format signals better
#     #     strong_signals = signals_data.get('strong_signals', [])
#     #     weak_signals = signals_data.get('weak_signals', [])
        
#     #     # Create comprehensive signal descriptions
#     #     signal_descriptions = []
#     #     for signal in strong_signals:
#     #         title = signal.get('title', 'Unknown')
#     #         desc = signal.get('description', '')
#     #         category = signal.get('category', 'General')
#     #         signal_descriptions.append(f"STRONG: {title} - {desc} (Category: {category})")
        
#     #     for signal in weak_signals:
#     #         title = signal.get('title', 'Unknown')
#     #         desc = signal.get('description', '')
#     #         category = signal.get('category', 'General')
#     #         signal_descriptions.append(f"WEAK: {title} - {desc} (Category: {category})")
        
#     #     # Enhanced prompt with specific instructions
#     #     prompt = f"""
#     #     You are conducting a comprehensive STEEPV analysis for the domain: "{domain}"

#     #     CONTEXT:
#     #     - Domain: {domain}
#     #     - Available Signals: {len(signal_descriptions)} signals identified
#     #     - Document Context Available: {'Yes' if document_text else 'No'}

#     #     SIGNALS TO ANALYZE:
#     #     {chr(10).join(signal_descriptions[:15])}

#     #     DOCUMENT CONTEXT:
#     #     {document_text[:3000] if document_text else "No document context provided"}

#     #     TASK: Analyze ALL available information and provide 3-5 relevant factors for EACH STEEPV category. 
#     #     Even if direct evidence is limited, use logical inference and domain knowledge.

#     #     STEEPV FRAMEWORK DEFINITIONS:
#     #     - Social: Cultural trends, social movements, lifestyle changes, community behaviors, social media impact
#     #     - Technological: Digital innovations, emerging tech, automation, AI, digital transformation, tech adoption
#     #     - Economic: Economic conditions, funding, revenue models, cost structures, market size, economic policies, financial factors
#     #     - Environmental: Climate factors, sustainability, environmental regulations, green initiatives, resource scarcity
#     #     - Political: Government policies, political stability, public sector initiatives, governance changes, regulations, legal framework
#     #     - Values: Ethical considerations, moral frameworks, cultural values, social responsibility, belief systems

#     #     INSTRUCTIONS:
#     #     1. For each category, provide 3-5 specific, actionable factors
#     #     2. Base factors on signals, document content, and logical domain analysis
#     #     3. If direct evidence is limited, use reasonable inference
#     #     4. Make factors specific to the "{domain}" domain
#     #     5. Ensure NO category is left empty
#     #     6. Focus on factors that could impact future development

#     #     REQUIRED JSON FORMAT (ensure ALL categories have factors):
#     #     {{
#     #         "Social": ["factor1", "factor2", "factor3", "factor4"],
#     #         "Technological": ["factor1", "factor2", "factor3", "factor4"],
#     #         "Economic": ["factor1", "factor2", "factor3", "factor4"],
#     #         "Environmental": ["factor1", "factor2", "factor3", "factor4"],
#     #         "Political": ["factor1", "factor2", "factor3", "factor4"],
#     #         "Values": ["factor1", "factor2", "factor3", "factor4"]
#     #     }}

#     #     CRITICAL: Every category must contain at least 3 factors.
#     #     """
        
#     #     try:
#     #         chat_completion = self.client.chat.completions.create(
#     #             messages=[
#     #                 {
#     #                     "role": "system",
#     #                     "content": """You are a senior strategic foresight analyst specializing in STEEPV methodology. 
#     #                     Your role is to provide comprehensive analysis across all dimensions, ensuring no category is left empty. 
#     #                     You must use both explicit evidence and reasonable inference based on domain expertise.
#     #                     Always respond with valid, complete JSON containing factors for all 10 categories."""
#     #                 },
#     #                 {"role": "user", "content": prompt}
#     #             ],
#     #             model=self.model,
#     #             max_tokens=2000,  # Increased token limit
#     #             temperature=0.6  # Balanced creativity and consistency
#     #         )
            
#     #         response_text = chat_completion.choices[0].message.content
#     #         # print(f"Raw STEEPV Response: {response_text}")  # Debug logging
            
#     #         # Enhanced JSON parsing
#     #         parsed_result = self._parse_json_response(response_text)
            
#     #         # Validate and ensure all categories have content
#     #         steepv_categories = [
#     #             "Social", "Technological", "Economic", "Environmental", "Political", "Values"
#     #         ]
            
#     #         # Fill empty categories with generic factors if needed
#     #         for category in steepv_categories:
#     #             if category not in parsed_result or not parsed_result[category]:
#     #                 parsed_result[category] = [
#     #                     f"General {category.lower()} considerations for {domain}",
#     #                     f"Potential {category.lower()} impacts on sector development", 
#     #                     f"Future {category.lower()} trends affecting {domain}"
#     #                 ]
            
#     #         # print(f"Final STEEPV Result: {parsed_result}")  # Debug logging
#     #         return parsed_result
                    
#     #     except Exception as e:
#     #         # print(f"STEEPV Generation Error: {str(e)}")
#     #         # Return template with placeholder content instead of error
#     #         return {
#     #             "Social": [f"Social factors affecting {domain}", "Community engagement patterns", "Cultural adoption trends"],
#     #             "Technological": [f"Technology trends in {domain}", "Digital transformation impacts", "Innovation opportunities"],
#     #             "Economic": [f"Economic factors in {domain}", "Funding availability", "Cost considerations"],
#     #             "Environmental": [f"Environmental impact of {domain}", "Sustainability requirements", "Climate considerations"],
#     #             "Political": [f"Political factors affecting {domain}", "Government support", "Policy implications"],
#     #             "Values": [f"Value considerations in {domain}", "Ethical frameworks", "Cultural alignment factors"]
#     #         }

#     def generate_steepv_analysis(self, domain: str, signals_data: Dict, document_text: str, interview_insights: Dict = None) -> Dict[str, List[str]]:
#         """Generate comprehensive STEEPV analysis based on signals, document, and interview data."""
        
#         # Extract and format signals better
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
        
#         # Create comprehensive signal descriptions
#         signal_descriptions = []
#         for signal in strong_signals:
#             title = signal.get('title', 'Unknown')
#             desc = signal.get('description', '')
#             category = signal.get('category', 'General')
#             signal_descriptions.append(f"STRONG: {title} - {desc} (Category: {category})")
        
#         for signal in weak_signals:
#             title = signal.get('title', 'Unknown')
#             desc = signal.get('description', '')
#             category = signal.get('category', 'General')
#             signal_descriptions.append(f"WEAK: {title} - {desc} (Category: {category})")
        
#         # Format interview insights if available
#         interview_context = ""
#         if interview_insights and not interview_insights.get('error'):
#             challenges = interview_insights.get('challenges', [])
#             opportunities = interview_insights.get('opportunities', [])
#             visions = interview_insights.get('visions', [])
            
#             interview_context = f"""
            
#             INTERVIEW INSIGHTS FOR STEEPV ANALYSIS:
#             Challenges Identified: {', '.join(challenges[:5])}
#             Opportunities Identified: {', '.join(opportunities[:5])}
#             Future Visions: {', '.join(visions[:5])}
            
#             NOTE: Use these insights across STEEPV categories:
#             - Challenges may reveal Social, Political, or Economic barriers
#             - Opportunities may indicate Technological or Economic drivers
#             - Visions may reflect Values and future Environmental/Political aspirations
#             """
        
#         # Enhanced prompt with interview integration
#         prompt = f"""
#         You are conducting a comprehensive STEEPV analysis for the domain: "{domain}"

#         CONTEXT:
#         - Domain: {domain}
#         - Available Signals: {len(signal_descriptions)} signals identified
#         - Document Context Available: {'Yes' if document_text else 'No'}
#         - Interview Insights Available: {'Yes' if interview_insights and not interview_insights.get('error') else 'No'}

#         SIGNALS TO ANALYZE:
#         {chr(10).join(signal_descriptions[:15])}

#         DOCUMENT CONTEXT:
#         {document_text[:2500] if document_text else "No document context provided"}
#         {interview_context}

#         TASK: Analyze ALL available information (signals, document, AND interview insights) and provide 3-5 relevant factors for EACH STEEPV category.

#         STEEPV FRAMEWORK WITH INTERVIEW INTEGRATION:
#         - Social: Cultural trends, social movements, lifestyle changes, community behaviors, social challenges from interviews
#         - Technological: Digital innovations, emerging tech, automation, AI, technological opportunities from interviews
#         - Economic: Economic conditions, funding, revenue models, cost structures, economic challenges and opportunities from interviews
#         - Environmental: Climate factors, sustainability, environmental regulations, environmental visions from interviews
#         - Political: Government policies, political stability, public sector initiatives, political challenges from interviews
#         - Values: Ethical considerations, moral frameworks, cultural values, value-based visions from interviews

#         INSTRUCTIONS:
#         1. For each category, provide 3-5 specific, actionable factors
#         2. Base factors on signals, document content, AND interview insights
#         3. Explicitly reference interview insights where relevant
#         4. Make factors specific to the "{domain}" domain
#         5. Ensure NO category is left empty
#         6. Focus on factors that could impact future development

#         REQUIRED JSON FORMAT (ensure ALL categories have factors):
#         {{
#             "Social": ["factor1", "factor2", "factor3", "factor4"],
#             "Technological": ["factor1", "factor2", "factor3", "factor4"],
#             "Economic": ["factor1", "factor2", "factor3", "factor4"],
#             "Environmental": ["factor1", "factor2", "factor3", "factor4"],
#             "Political": ["factor1", "factor2", "factor3", "factor4"],
#             "Values": ["factor1", "factor2", "factor3", "factor4"]
#         }}

#         CRITICAL: Every category must contain at least 3 factors that integrate insights from ALL available sources.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": """You are a senior strategic foresight analyst specializing in STEEPV methodology. 
#                         Your role is to provide comprehensive analysis across all dimensions, ensuring no category is left empty. 
#                         You must integrate evidence from documents, signals, AND interview insights effectively.
#                         Always respond with valid, complete JSON containing factors for all categories."""
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=2000,
#                 temperature=0.6
#             )
            
#             response_text = chat_completion.choices[0].message.content
            
#             # Enhanced JSON parsing
#             parsed_result = self._parse_json_response(response_text)
            
#             # Validate and ensure all categories have content
#             steepv_categories = [
#                 "Social", "Technological", "Economic", "Environmental", "Political", "Values"
#             ]
            
#             # Fill empty categories with generic factors if needed
#             for category in steepv_categories:
#                 if category not in parsed_result or not parsed_result[category]:
#                     parsed_result[category] = [
#                         f"General {category.lower()} considerations for {domain}",
#                         f"Potential {category.lower()} impacts on sector development", 
#                         f"Future {category.lower()} trends affecting {domain}"
#                     ]
            
#             return parsed_result
                    
#         except Exception as e:
#             # Return template with placeholder content instead of error
#             return {
#                 "Social": [f"Social factors affecting {domain}", "Community engagement patterns", "Cultural adoption trends"],
#                 "Technological": [f"Technology trends in {domain}", "Digital transformation impacts", "Innovation opportunities"],
#                 "Economic": [f"Economic factors in {domain}", "Funding availability", "Cost considerations"],
#                 "Environmental": [f"Environmental impact of {domain}", "Sustainability requirements", "Climate considerations"],
#                 "Political": [f"Political factors affecting {domain}", "Government support", "Policy implications"],
#                 "Values": [f"Value considerations in {domain}", "Ethical frameworks", "Cultural alignment factors"]
#             }

#     def _parse_json_response(self, response_text: str) -> Dict:
#         """Enhanced JSON parsing with better error handling."""
#         import json
#         import re
        
#         try:
#             # First try direct JSON parsing
#             return json.loads(response_text)
#         except:
#             try:
#                 # Look for JSON in code blocks
#                 json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
#                 if json_match:
#                     return json.loads(json_match.group(1))
                
#                 # Look for JSON-like structure without code blocks
#                 json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
#                 if json_match:
#                     return json.loads(json_match.group(0))
                    
#             except Exception as e:
#                 pass
#                 # print(f"JSON parsing error: {e}")
                
#             # Return empty dict if all parsing fails
#             return {}

#     def generate_ai_suggestions(self, domain: str, signals_data: Dict) -> List[Dict]:
#         """Generate AI-powered suggestions for additional signals to consider."""
        
#         existing_signals = []
#         for signal in signals_data.get('strong_signals', []) + signals_data.get('weak_signals', []):
#             existing_signals.append(signal.get('title', ''))
        
#         prompt = f"""
#         Given the domain "{domain}" and the following existing signals, suggest 3-5 additional signals 
#         that should be monitored for comprehensive foresight analysis.

#         Existing Signals:
#         {chr(10).join(existing_signals)}

#         Provide suggestions for signals that:
#         1. Are not already covered
#         2. Are relevant to the domain
#         3. Could significantly impact future scenarios
#         4. Come from different perspectives or sectors

#         Format as JSON:
#         {{
#             "suggestions": [
#                 {{
#                     "title": "Suggested signal title",
#                     "description": "Why this signal is important to monitor",
#                     "category": "Strong/Weak",
#                     "rationale": "Why this wasn't covered in existing signals"
#                 }}
#             ]
#         }}
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in signal detection and strategic foresight analysis. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1000,
#                 temperature=0.8
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             parsed_response = self._parse_json_response(response_text)
            
#             if 'error' in parsed_response:
#                 return [{"error": parsed_response['error'], "raw_response": parsed_response.get('raw_response', '')}]
            
#             return parsed_response.get('suggestions', [])
                
#         except Exception as e:
#             return [{"error": f"Failed to generate suggestions: {str(e)}"}]

#     # def generate_futures_triangle(self, domain: str, signals_data: Dict, steepv_data: Dict) -> Dict[str, Any]:
#     #     """Generate Futures Triangle analysis based on signals and STEEPV data."""
        
#     #     # Extract signals for context
#     #     strong_signals = signals_data.get('strong_signals', [])
#     #     weak_signals = signals_data.get('weak_signals', [])
        
#     #     # Format signals for prompt
#     #     strong_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in strong_signals])
#     #     weak_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in weak_signals])
        
#     #     # Format STEEPV for context
#     #     steepv_text = ""
#     #     for category, factors in steepv_data.items():
#     #         if factors:
#     #             steepv_text += f"\n{category}: {', '.join(factors[:3])}"
        
#     #     prompt = f"""
#     #     As a strategic foresight analyst, create a Futures Triangle analysis for the domain "{domain}".

#     #     Based on the following analysis:

#     #     STRONG SIGNALS:
#     #     {strong_signals_text}

#     #     WEAK SIGNALS:
#     #     {weak_signals_text}

#     #     STEEPV ANALYSIS:
#     #     {steepv_text}

#     #     Generate a Futures Triangle with three forces, each with subcategories:

#     #     1. WEIGHT OF THE PAST:
#     #     - Obstacles & Challenges: Historical constraints, legacy systems, resistance factors
#     #     - Values to Preserve: Valuable traditions, cultural practices, established successes

#     #     2. PUSH OF THE PRESENT:
#     #     - Current Trends: Ongoing developments and momentum
#     #     - Strong Drivers: Key forces propelling change forward

#     #     3. PULL OF THE FUTURE:
#     #     - Future Visions: Aspirational goals and desired outcomes
#     #     - Emerging Possibilities: New opportunities and innovations

#     #     Format your response as JSON:
#     #     {{
#     #         "weight_of_past": {{
#     #             "obstacles_challenges": [
#     #                 "obstacle or challenge 1",
#     #                 "obstacle or challenge 2",
#     #                 "obstacle or challenge 3"
#     #             ],
#     #             "values_to_preserve": [
#     #                 "valuable tradition 1",
#     #                 "valuable tradition 2", 
#     #                 "valuable tradition 3"
#     #             ]
#     #         }},
#     #         "push_of_present": {{
#     #             "current_trends": [
#     #                 "current trend 1",
#     #                 "current trend 2",
#     #                 "current trend 3"
#     #             ],
#     #             "strong_drivers": [
#     #                 "driving force 1",
#     #                 "driving force 2",
#     #                 "driving force 3"
#     #             ]
#     #         }},
#     #         "pull_of_future": {{
#     #             "future_visions": [
#     #                 "future vision 1",
#     #                 "future vision 2",
#     #                 "future vision 3"
#     #             ],
#     #             "emerging_possibilities": [
#     #                 "emerging possibility 1",
#     #                 "emerging possibility 2",
#     #                 "emerging possibility 3"
#     #             ]
#     #         }}
#     #     }}

#     #     Ensure each subcategory has 3-4 specific factors relevant to {domain}.
#     #     """
        
#     #     try:
#     #         chat_completion = self.client.chat.completions.create(
#     #             messages=[
#     #                 {
#     #                     "role": "system",
#     #                     "content": "You are an expert in futures studies and the Futures Triangle methodology. Always respond with valid JSON format."
#     #                 },
#     #                 {"role": "user", "content": prompt}
#     #             ],
#     #             model=self.model,
#     #             max_tokens=2000,
#     #             temperature=0.7
#     #         )
            
#     #         response_text = chat_completion.choices[0].message.content
#     #         return self._parse_json_response(response_text)
                
#     #     except Exception as e:
#     #         return {"error": f"Failed to generate futures triangle: {str(e)}"}

#     # Replace the generate_futures_triangle method in main.py:

#     def generate_futures_triangle(self, domain: str, signals_data: Dict, steepv_data: Dict) -> Dict[str, Any]:
#         """Generate Futures Triangle analysis based on signals and STEEPV data."""
        
#         # Extract signals for context
#         strong_signals = signals_data.get('strong_signals', [])
#         weak_signals = signals_data.get('weak_signals', [])
        
#         # Format signals for prompt
#         strong_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in strong_signals])
#         weak_signals_text = "\n".join([f"- {signal.get('title', '')}: {signal.get('description', '')}" for signal in weak_signals])
        
#         # Format STEEPV for context
#         steepv_text = ""
#         for category, factors in steepv_data.items():
#             if factors:
#                 steepv_text += f"\n{category}: {', '.join(factors[:3])}"
        
#         # Add interview insights if available
#         interview_context = ""
#         if 'interview_insights' in signals_data:
#             insights = signals_data['interview_insights']
#             interview_context = f"""
            
#             INTERVIEW INSIGHTS:
#             Challenges Identified: {', '.join(insights.get('challenges', [])[:3])}
#             Opportunities Identified: {', '.join(insights.get('opportunities', [])[:3])}
#             Future Visions Mentioned: {', '.join(insights.get('visions', [])[:3])}
#             """
        
#         prompt = f"""
#         As a strategic foresight analyst, create a Futures Triangle analysis for the domain "{domain}".

#         Based on the following comprehensive analysis:

#         STRONG SIGNALS:
#         {strong_signals_text}

#         WEAK SIGNALS:
#         {weak_signals_text}

#         STEEPV ANALYSIS:
#         {steepv_text}
#         {interview_context}

#         Generate a Futures Triangle with three forces, each with subcategories:

#         1. WEIGHT OF THE PAST:
#         - Obstacles & Challenges: Historical constraints, legacy systems, resistance factors, challenges from interviews
#         - Values to Preserve: Valuable traditions, cultural practices, established successes

#         2. PUSH OF THE PRESENT:
#         - Current Trends: Ongoing developments and momentum from strong signals
#         - Strong Drivers: Key forces propelling change forward, opportunities identified

#         3. PULL OF THE FUTURE:
#         - Future Visions: Aspirational goals and desired outcomes, interview visions
#         - Emerging Possibilities: New opportunities and innovations from weak signals

#         IMPORTANT: Integrate insights from interview data where relevant, especially:
#         - Interview challenges should inform "Obstacles & Challenges"
#         - Interview opportunities should inform "Strong Drivers" 
#         - Interview visions should inform "Future Visions"

#         Format your response as JSON:
#         {{
#             "weight_of_past": {{
#                 "obstacles_challenges": [
#                     "obstacle or challenge 1",
#                     "obstacle or challenge 2",
#                     "obstacle or challenge 3"
#                 ],
#                 "values_to_preserve": [
#                     "valuable tradition 1",
#                     "valuable tradition 2", 
#                     "valuable tradition 3"
#                 ]
#             }},
#             "push_of_present": {{
#                 "current_trends": [
#                     "current trend 1",
#                     "current trend 2",
#                     "current trend 3"
#                 ],
#                 "strong_drivers": [
#                     "driving force 1",
#                     "driving force 2",
#                     "driving force 3"
#                 ]
#             }},
#             "pull_of_future": {{
#                 "future_visions": [
#                     "future vision 1",
#                     "future vision 2",
#                     "future vision 3"
#                 ],
#                 "emerging_possibilities": [
#                     "emerging possibility 1",
#                     "emerging possibility 2",
#                     "emerging possibility 3"
#                 ]
#             }}
#         }}

#         Ensure each subcategory has 3-4 specific factors relevant to {domain}.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert in futures studies and the Futures Triangle methodology. Always respond with valid JSON format. Integrate interview insights meaningfully into the analysis."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=2000,
#                 temperature=0.7
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to generate futures triangle: {str(e)}"}
    
#     def analyze_interview_data(self, domain: str, interview_text: str) -> Dict[str, Any]:
#         """Analyze interview data to extract challenges, opportunities, and visions."""
        
#         prompt = f"""
#         As an expert analyst, analyze the following interview data for the domain "{domain}".
        
#         Interview Content:
#         {interview_text[:4000]}  # Limit content to avoid token limits
        
#         Extract and categorize the key insights into:
#         1. Top Challenges - main obstacles, problems, or difficulties mentioned
#         2. Key Opportunities - opportunities, potential solutions, or positive developments
#         3. Future Visions - aspirations, goals, or desired future states mentioned
        
#         Format your response as JSON:
#         {{
#             "challenges": [
#                 "challenge 1",
#                 "challenge 2",
#                 "challenge 3",
#                 "challenge 4"
#             ],
#             "opportunities": [
#                 "opportunity 1",
#                 "opportunity 2", 
#                 "opportunity 3",
#                 "opportunity 4"
#             ],
#             "visions": [
#                 "vision 1",
#                 "vision 2",
#                 "vision 3",
#                 "vision 4"
#             ]
#         }}
        
#         Focus on the most significant and frequently mentioned themes.
#         """
        
#         try:
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert qualitative data analyst specializing in interview analysis and thematic extraction. Always respond with valid JSON format."
#                     },
#                     {"role": "user", "content": prompt}
#                 ],
#                 model=self.model,
#                 max_tokens=1500,
#                 temperature=0.6
#             )
            
#             response_text = chat_completion.choices[0].message.content
#             return self._parse_json_response(response_text)
                
#         except Exception as e:
#             return {"error": f"Failed to analyze interview data: {str(e)}"}


# # Utility functions for Streamlit integration
# def get_api_key():
#     """Get Groq API key from environment or user input."""
#     return os.getenv('GROQ_API_KEY', '')

# def initialize_processor():
#     """Initialize the DRI Foresight processor."""
#     api_key = get_api_key()
#     if not api_key:
#         raise ValueError("GROQ_API_KEY environment variable not set")
#     return DRIForesightProcessor(api_key)














