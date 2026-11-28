import os
import google.generativeai as genai

# Fetch API Key from environment
API_KEY = os.environ.get("GEMINI_API_KEY", "")
genai.configure(api_key=API_KEY)

gf_name = "Isra"
reason = "i hurted her"
image_url = "https://images.unsplash.com/photo-1518199266791-5375a83190b7?q=80&w=1000&auto=format&fit=crop" # Placeholder romantic image
wants_shayari = "y"

ai_prompt = f"Write a sincere, emotional apology letter from Md to his girlfriend, {gf_name}. The reason for the apology is: {reason}. "
if wants_shayari == 'y':
    ai_prompt += "Conclude the message with a deeply romantic and touching Hindi apology shayari. Format the response with HTML <br> tags for line breaks."

print("\n⏳ Asking Gemini to write the perfect words...")

try:
    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content(ai_prompt)
    apology_text = response.text
except Exception as e:
    print(f"❌ Error connecting to Gemini: {e}")
    exit(1)

html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>I'm Sorry {gf_name} ❤️</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Quicksand:wght@300;500&display=swap');

        body {{
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            background: linear-gradient(135deg, #fff5f5 0%, #fed7d7 100%);
            font-family: 'Quicksand', sans-serif;
            overflow-x: hidden;
        }}

        .container {{
            text-align: center;
            background: rgba(255, 255, 255, 0.9);
            padding: 40px;
            border-radius: 30px;
            box-shadow: 0 20px 50px rgba(226, 62, 87, 0.1);
            max-width: 600px;
            width: 90%;
            position: relative;
            z-index: 10;
            animation: fadeIn 1.5s ease-out;
        }}

        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(20px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        h1 {{
            font-family: 'Dancing Script', cursive;
            color: #e53e3e;
            font-size: 3rem;
            margin-bottom: 20px;
        }}

        .profile-img {{
            width: 200px;
            height: 200px;
            border-radius: 50%;
            object-fit: cover;
            border: 8px solid white;
            box-shadow: 0 10px 20px rgba(0,0,0,0.1);
            margin-bottom: 20px;
            transition: transform 0.5s ease;
        }}

        .profile-img:hover {{
            transform: scale(1.05) rotate(5deg);
        }}

        .message-box {{
            font-size: 1.2rem;
            line-height: 1.8;
            color: #4a5568;
            text-align: left;
            margin-bottom: 30px;
            background: #fff;
            padding: 25px;
            border-radius: 20px;
            border-left: 5px solid #e53e3e;
        }}

        .question {{
            font-size: 1.5rem;
            font-weight: 500;
            color: #2d3748;
            margin-bottom: 25px;
        }}

        .btn-group {{
            display: flex;
            justify-content: center;
            gap: 20px;
            position: relative;
            height: 60px;
        }}

        .btn {{
            padding: 12px 35px;
            font-size: 1.2rem;
            border: none;
            border-radius: 50px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-family: 'Quicksand', sans-serif;
            font-weight: 500;
        }}

        .btn-yes {{
            background: #e53e3e;
            color: white;
            box-shadow: 0 4px 15px rgba(229, 62, 62, 0.4);
        }}

        .btn-yes:hover {{
            background: #c53030;
            transform: scale(1.1);
        }}

        .btn-no {{
            background: #edf2f7;
            color: #4a5568;
            position: absolute;
        }}

        #success-msg {{
            display: none;
            font-family: 'Dancing Script', cursive;
            color: #e53e3e;
            font-size: 2.5rem;
            margin-top: 20px;
            animation: popIn 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }}

        @keyframes popIn {{
            0% {{ transform: scale(0); }}
            100% {{ transform: scale(1); }}
        }}

        .floating-heart {{
            position: fixed;
            color: #feb2b2;
            font-size: 1.5rem;
            user-select: none;
            pointer-events: none;
            z-index: 1;
            animation: floatUp 4s linear infinite;
        }}

        @keyframes floatUp {{
            0% {{ transform: translateY(100vh) rotate(0deg); opacity: 1; }}
            100% {{ transform: translateY(-100px) rotate(360deg); opacity: 0; }}
        }}
    </style>
</head>
<body>
    <div id="hearts-container"></div>
    
    <div class="container">
        <h1>I'm So Sorry, {gf_name} ❤️</h1>
        <img src="{image_url}" class="profile-img" alt="My heart">
        
        <div class="message-box">
            {apology_text}
        </div>

        <div id="interactive-area">
            <div class="question">Will you forgive me? 🥺</div>
            <div class="btn-group">
                <button class="btn btn-yes" onclick="forgiven()">Yes</button>
                <button class="btn btn-no" id="no-btn" onmouseover="moveNo()">No</button>
            </div>
        </div>

        <div id="success-msg">
            Yay! I love you so much! ❤️✨
        </div>
    </div>

    <script>
        function createHeart() {{
            const heart = document.createElement('div');
            heart.classList.add('floating-heart');
            heart.innerHTML = '❤️';
            heart.style.left = Math.random() * 100 + 'vw';
            heart.style.animationDuration = (Math.random() * 2 + 3) + 's';
            heart.style.opacity = Math.random();
            document.getElementById('hearts-container').appendChild(heart);
            
            setTimeout(() => {{
                heart.remove();
            }}, 4000);
        }}

        setInterval(createHeart, 300);

        function moveNo() {{
            const btn = document.getElementById('no-btn');
            const container = document.querySelector('.container');
            const rect = container.getBoundingClientRect();
            
            const maxX = rect.width - btn.offsetWidth;
            const maxY = rect.height - btn.offsetHeight;
            
            // Keep it inside the container but away from the mouse
            const newX = Math.random() * (maxX - 40) + 20;
            const newY = Math.random() * (maxY - 40) + 20;
            
            btn.style.left = newX + 'px';
            btn.style.top = newY + 'px';
        }}

        function forgiven() {{
            document.getElementById('interactive-area').style.display = 'none';
            document.getElementById('success-msg').style.display = 'block';
            
            // Burst of hearts
            for(let i=0; i<30; i++) {{
                setTimeout(createHeart, i * 50);
            }}
        }}
    </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)
    
print("✅ Website successfully created as 'index.html'!")
