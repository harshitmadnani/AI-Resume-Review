prompt = f"""
Extract resume information.

Return ONLY JSON.

Format:

{{
   "name":"",
   "email":"",
   "phone":"",
   "linkedin":"",
   "summary":"",
   "skills":[],
   "experience":[],
   "education":[]
}}

Resume:

{resume}
"""