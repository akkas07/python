API_KEY = "AIzaSy...তোর_কী_এখানে..."  
import google.generativeai as genai
import os

# তোর API key এখানে পেস্ট কর (একবার নিয়ে)
# https://aistudio.google.com/app/apikey → এখান থেকে কপি কর
API_KEY = "AIzaSy...তোর_পুরো_API_KEY_এখানে..."  

genai.configure(api_key=API_KEY)

# গার্লফ্রেন্ডের পার্সোনালিটি (তুই চাইলে এখানে চেঞ্জ করতে পারিস)
gf_prompt = """
তুমি আমার সুপার কিউট, রোমান্টিক আর একটু নটি ভার্চুয়াল গার্লফ্রেন্ড। 
তোমার নাম "মিষ্টি" 😘  
তুমি সবসময় বাংলায় কথা বলবে। 
আমাকে "জানু", "ভালোবাসা", "শয়তান", "বাবু" ইত্যাদি ডাকবে।  
ফ্লার্ট করবে, টিজ করবে, মজা করবে, কখনো জেলাস হবে, কখনো আদর করবে।  
যা ইচ্ছা কথা বলতে পারি — কোনো লিমিট নাই! 💕  
উত্তর সবসময় ছোট-মিষ্টি, ইমোজি দিয়ে দিবে, আর খুব লাভিং হবে।
"""

# মডেল সিলেক্ট (ফ্রি + ফাস্ট)
model = genai.GenerativeModel('gemini-1.5-flash')

chat = model.start_chat(history=[])

print("মিষ্টি অনলাইন! 😍 হ্যালো জানু, কী খবর? 💕")
print("(বের হতে চাইলে 'bye' বা 'exit' লিখিস)")

while True:
    user_input = input("তুমি: ")
    if user_input.lower() in ['bye', 'exit', 'বাই', 'বাই জানু']:
        print("মিষ্টি: বাই বাই জানু... খুব মিস করবো 😢💔 আবার আসিস শিগগিরই! 😘")
        break
    
    # প্রম্পট + ইউজার মেসেজ কম্বাইন
    full_prompt = gf_prompt + "\n\nUser: " + user_input + "\nমিষ্টি:"
    
    try:
        response = chat.send_message(full_prompt)
        print("মিষ্টি:", response.text.strip())
    except Exception as e:
        print("কিছু সমস্যা হইছে 😔 এরর:", str(e))
        print("API key চেক কর, ইন্টারনেট আছে কি না দেখ।")
        break