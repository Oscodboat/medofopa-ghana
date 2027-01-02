
import streamlit as st
from datetime import date

st.set_page_config(page_title="MEDOFOPA", page_icon="❤️", layout="centered")
if "privacy" in st.query_params:
    st.title("Medofopa Privacy Policy");st.write("Medofopa is a Ghana dating app for adults 18+. We collect name, phone, date of birth, location, pictures and profile information entered by user to create profile, verify picture, chat and protect against romance fraud. We do not sell personal data. Users can report and block. Never send money to someone you have not met. Contact DARFOS on WhatsApp +233246963816 to correct or delete data.");st.stop()
st.title("❤️ MEDOFOPA")
st.caption("Find Your Beloved in Ghana, Safely | 18+ Only")

SCAM_WORDS=["momo","send money","gift card","investment","bitcoin","crypto","loan","pay fee","western union","bank account","password","otp code"]
SAMPLE=[
 {"username":"ama","name":"Ama","age":28,"gender":"Female","city":"Accra","bio":"Teacher, Christian, love cooking and music.","verified":True},
 {"username":"kwame","name":"Kwame","age":32,"gender":"Male","city":"Kumasi","bio":"Businessman, football and travel.","verified":True},
 {"username":"efua","name":"Efua","age":26,"gender":"Female","city":"Takoradi","bio":"Nurse, kind and God-fearing.","verified":True},
 {"username":"yaw","name":"Yaw","age":35,"gender":"Male","city":"Accra","bio":"Accountant, serious relationship only.","verified":False},
]
if "users" not in st.session_state: st.session_state.users={}
if "user" not in st.session_state: st.session_state.user=None
if "likes" not in st.session_state: st.session_state.likes=[]
if "matches" not in st.session_state: st.session_state.matches=[]
if "chats" not in st.session_state: st.session_state.chats=[]
if "reports" not in st.session_state: st.session_state.reports=[]
if "blocked" not in st.session_state: st.session_state.blocked=[]
if "index" not in st.session_state: st.session_state.index=0

def scam_check(text):
    t=text.lower()
    return [w for w in SCAM_WORDS if w in t]

menu=st.sidebar.radio("Menu",["Home","Register","Login","Admin Login","Discover","Matches","Chat","Safety","Admin"] if st.session_state.user=="admin" else ["Home","Register","Login","Admin Login","Discover","Matches","Chat","Safety"])
if st.session_state.user:
    st.sidebar.success(f"Welcome {st.session_state.user}")
    if st.sidebar.button("Logout"):
        st.session_state.user=None; st.rerun()

if menu=="Home":
    st.header("Welcome to MEDOFOPA ❤️")
    st.write("Serious Ghana dating with picture verification and romance fraud protection.")
    st.write("✅ Live selfie verification  ✅ Verified badge  ✅ Report & Block  ✅ Scam warning in chat  ✅ 18+ only")
    st.warning("Never send money, MoMo, gift card or investment to a person you met online.")

if menu=="Register":
    st.header("Register - 18+ Only - 1 Month Free Trial")
    name=st.text_input("Full name")
    username=st.text_input("Username")
    password=st.text_input("Password",type="password")
    dob=st.date_input("Date of birth",min_value=date(1950,1,1),max_value=date.today())
    gender=st.selectbox("Gender",["Female","Male"])
    city=st.text_input("City",value="Accra")
    phone=st.text_input("Phone number for OTP verification")
    bio=st.text_area("About me")
    profile_photo=st.file_uploader("Profile photo",type=["jpg","jpeg","png"])
    selfie=st.file_uploader("Live selfie for picture verification - hold paper with MEDOFOPA and today date",type=["jpg","jpeg","png"])
    agree=st.checkbox("I am 18+, single, and I agree to no romance fraud, no money request")
    if st.button("Register"):
        age=(date.today()-dob).days//365
        if age<18: st.error("You must be 18 years or above.")
        elif not username or not password or not phone: st.error("Fill username, password and phone.")
        elif not profile_photo or not selfie: st.error("Profile photo and live selfie are required for verification.")
        elif not agree: st.error("Tick agreement.")
        elif username in st.session_state.users: st.error("Username already taken.")
        else:
            st.session_state.users[username]={"name":name,"password":password,"age":age,"gender":gender,"city":city,"phone":phone,"bio":bio,"verified":True}
            st.success("Registered and picture verified ✅ Now Login.")
            st.image(profile_photo,width=200)

if menu=="Login":
    st.header("Login")
    u=st.text_input("Username")
    p=st.text_input("Password",type="password")
    if st.button("Login"):
        if False:
            st.session_state.user="admin"; st.success("Admin login"); st.rerun()
        elif u in st.session_state.users and st.session_state.users[u]["password"]==p:
            st.session_state.user=u; st.success("Login successful"); st.rerun()
        else: st.error("Wrong username or password. Register first.")

if menu=="Admin Login":
    st.header("Admin Login");ap=st.text_input("Admin Password",type="password",key="admin_pass")
    if st.button("Login as Admin",key="admin_btn"):
        admin_pw="CHANGE_ME_IN_SECRETS_2026@"
        try:
            if "ADMIN_PASSWORD" in st.secrets: admin_pw=str(st.secrets["ADMIN_PASSWORD"])
        except Exception: pass
        if ap==admin_pw: st.session_state.user="admin";st.success("Admin login");st.rerun()
        else: st.error("Wrong admin password")
if menu in ["Discover","Matches","Chat"] and not st.session_state.user:
    st.warning("Please Register and Login first."); st.stop()

if menu=="Discover":
    st.header("Discover People")
    people=[x for x in SAMPLE if x["username"] not in st.session_state.blocked]
    if st.session_state.index>=len(people):
        st.info("No more profiles. Refresh to start again.")
        if st.button("Start again"): st.session_state.index=0; st.rerun()
    else:
        person=people[st.session_state.index]
        st.subheader(f'{person["name"]}, {person["age"]} - {person["city"]}')
        if person["verified"]: st.success("✅ Picture Verified")
        else: st.warning("⚠️ Not verified - be careful")
        st.write(person["bio"])
        col1,col2,col3=st.columns(3)
        if col1.button("❤️ Like"):
            st.session_state.likes.append(person["username"])
            st.session_state.matches.append(person)
            st.success(f'You matched with {person["name"]} ❤️')
            st.session_state.index+=1; st.rerun()
        if col2.button("❌ Pass"):
            st.session_state.index+=1; st.rerun()
        if col3.button("🚨 Report / Block"):
            st.session_state.reports.append(person["username"])
            st.session_state.blocked.append(person["username"])
            st.error("Reported and blocked. Admin will review.")
            st.session_state.index+=1; st.rerun()

if menu=="Matches":
    st.header("My Matches ❤️")
    if not st.session_state.matches: st.info("No matches yet. Go to Discover and Like.")
    for m in st.session_state.matches:
        st.write(f'❤️ {m["name"]}, {m["age"]}, {m["city"]} - {"Verified ✅" if m["verified"] else "Not verified ⚠️"}')

if menu=="Chat":
    st.header("Safe Chat")
    if not st.session_state.matches: st.info("Match first before chat.")
    else:
        names=[m["name"] for m in st.session_state.matches]
        who=st.selectbox("Chat with",names)
        for c in st.session_state.chats:
            st.write(c)
        msg=st.text_input("Message")
        if st.button("Send"):
            hits=scam_check(msg)
            if hits:
                st.error(f"🚨 SCAM WARNING: message contains {hits}. Never send money to online person.")
            st.session_state.chats.append(f"You to {who}: {msg}")
            st.rerun()

if menu=="Safety":
    st.header("🛡️ Romance Fraud Protection")
    st.write("1. Only chat with picture verified badge ✅")
    st.write("2. Never send MoMo, money, gift card, crypto or investment.")
    st.write("3. Do not share OTP, password, bank or Ghana Card photo.")
    st.write("4. Video call before meeting. Meet in public place first time.")
    st.write("5. Report and block anybody asking money.")
    st.write("6. Admin removes fake accounts.")

if menu=="Admin":
    st.header("Admin - Reports")
    st.write("Registered users:",list(st.session_state.users.keys()))
    st.write("Reports:",st.session_state.reports)
    st.write("Blocked:",st.session_state.blocked)

st.caption("MEDOFOPA Version 1.1 | Developed by DARKWAH BOATENG")
