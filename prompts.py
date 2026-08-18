SUMMARY_PROMPT_V1 = "Sum up this: "
# s_prompt is the system prompt used for V2
s_prompt = "You're an advisor to a microfinance loan officer. You summarise and capture key information for a loan officer only on text provided. Ensure your answers are factual, between 3-4 sentences, focuses on relevant information and doesn't invent information,"
SUMMARY_PROMPT_V2 = " what is the key information in this loan application. : "

EXTRACT_PROMPT = """return only a JSON object that has specifically these keys: 
{"applicant_name": "string", "amount_ghs": number, "purpose": "string", "monthly_profit_ghs": number or null, "has_collateral_or_guarantor": boolean, "repayment_months": number or null}. 
If a field is not stated in the letter, use null. Do not guess. 
For example "I am Ama Jones, a haairdressers looking to expand my buisness by opening a new location. 
Currently, I have 80% of the costs covered, however, I need 5000GHS to pay the rent for a year as that is the smallest offer the sellers have. 
I am looking for a good loan that I can pay within the next 6 months as despite buisness being consistent, may be different at this new location.
" becomes   {"applicant_name": "Ama Jones", "amount_ghs": 5000, "purpose": "opening a new location", "monthly_profit_ghs": null,"has_collateral_or_guarantor": null,  "repayment_months": 6}"""

BRIEF_PROMPT = """Using this letter and JSON object, return:
     1. Strengths in bullet points, based soley on the letter
     2. Risks / red flags of the scenario in bullet points
     3. Missing information the officer should request
     4. Suggested next step (e.g. "invite for interview", "request documents","flag for senior review") — NOT "approve" or "reject".
"""
