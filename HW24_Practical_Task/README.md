# Homework 24 – Practical Task

## Files
- `extract_prompt.txt` → prompt LLM untuk ekstraksi informasi
- `parse_json.py` → Python script parsing output JSON

## Run
```bash
python parse_json.py


1. **Why use JSON?**  
   JSON is structured, machine-readable, and can be easily parsed by Python or any other programming language. This ensures the LLM output can be consumed reliably by downstream applications.  

2. **How does the LLM know the format?**  
   Because the prompt explicitly instructs the model to return the output in a strict JSON format, with predefined keys.  

3. **How does Python process the result?**  
   By using `json.loads()` to convert the string into a Python dictionary, then accessing the values by their keys (e.g., `data["product_name"]`).  

4. **What if the LLM returns invalid JSON?**  
   The script will raise a `JSONDecodeError`. To handle this, we can:  
   - Strengthen the prompt with instructions like *“Return valid JSON only, without extra text.”*  
   - Add error handling in Python using `try/except` to catch malformed output.  

5. **Why only print `product_name` and `price`?**  
   The task requires demonstrating that the JSON parsing works. Printing two key fields is enough to validate the extraction pipeline.  

---

## 4. Flow Diagram

Input Text
   ↓
Prompt (extract_prompt.txt)
   ↓
LLM generates JSON
   ↓
parse_json.py
   ↓
json.loads() → Python dict
   ↓
Print product_name & price
