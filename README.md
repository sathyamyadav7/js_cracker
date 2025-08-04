# CRACKER - JavaScript Sensitive Data Scanner

**CRACKER** is a Python tool that scans public JavaScript files for exposed **secrets** and **sensitive information** such as API keys, tokens, credentials, and hidden paths.

It is designed for:

- Ethical hackers & bug bounty hunters  
- Developers reviewing JS code  
- Security researchers auditing websites  

---

##  How It Works

CRACKER:
1. Takes a **JS file URL** or **text file of URLs**
2. Downloads each file to a temp folder
3. Scans using **20+ regex-based rules**
4. Shows results in **colored terminal output**
5. Saves matches to `js_cracker_results.txt`

---

##  What It Finds

CRACKER searches for **sensitive patterns**, including:

###  API Keys & Tokens
- `api_key`, `access_token`, `auth_token`, `refresh_token`
- `client_secret`, `secret_key`, `client_id`

###  Sessions & Auth
- `session_id`, `session_token`, `login_token`
- `credentials`, `basic_auth`, `bearer <token>`
- `password`

###  Emails
- Addresses like:
  - `admin@domain.com`
  - `user@outlook.com`
  - Any generic `user@site.tld`

###  Hidden URLs
- Paths indicating secrets or admin access:
  - `/admin`
  - `/config`
  - `/dashboard`
  - `/secrets`
  - `/hidden`
  - `/private`

The scanner uses flexible regular expressions and prints all matches in real-time.


##  Installation Guide

git clone https://github.com/yourusername/js-cracker.git
cd js-cracker
pip install -r requirements.txt
python3 -m venv venv
source venv/bin/activate     # On Windows: venv\Scripts\activate
python cracker.py https://example.com/app.js   # scan for single java script url
python cracker.py js_urls.txt        # scan for multiple  java script urls
