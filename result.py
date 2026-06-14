import streamlit as st
import base64

# ၁။ Session State ကို အစောဆုံး Initialize လုပ်ပါ
if 'submitted' not in st.session_state:
    st.session_state.submitted = False

# ၂။ ပုံကို base64 ပြောင်းတဲ့ Function
def get_image_base64(path):
    try:
        with open(path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode()
    except:
        return ""

img_data = get_image_base64("images-removebg-preview.png")

# Page Configuration
st.set_page_config(page_title="တက္ကသိုလ်ဝင်စာမေးပွဲ အောင်စာရင်း", layout="wide")

# CSS အပိုင်း (ဒီအပိုင်းက Design အလှဆုံးဖြစ်အောင် စီစဉ်ပေးထားပါတယ်)
st.markdown("""
    <style>
    .stApp { background-color: white;
            padding-left: 0px !important;
        padding-right: 0px !important; }
    .header-container {
        background: linear-gradient(90deg, #007bff, #28a745);
        padding: 40px 0; text-align: center; color: white;
        width: 100%; margin-top: -80px;
    }
    .logo-img { width: 120px; display: block; margin: 20px auto 0 auto; }
    .footer { position: fixed; left: 0; bottom: 0; width: 100%; background-color: #0056b3; color: white; text-align: center; padding: 10px 0; font-size: 12px; z-index: 1000; }
    
    /* Form နှင့် Button ပုံစံ */
    .stForm { background-color: #ffffff !important; border: 2px solid #007bff !important; border-radius: 15px !important; padding: 20px !important; }
    div.stFormSubmitButton > button { background-color: #28a745 !important; color: white !important; border: none !important; transition: 0.3s; }
    div.stFormSubmitButton > button:hover { background-color: #1e7e34 !important; }
    
    .result-success { padding: 15px; background-color: #d4edda; color: #155724; border-radius: 5px; font-weight: bold; margin-bottom: 20px; }
    </style>
""", unsafe_allow_html=True)

# Header Section
st.markdown(f"""
    <div class="header-container">
        <h1>ပညာရေးဝန်ကြီးဌာန</h1>
        <h3>မြန်မာနိုင်ငံစာစစ်ဦးစီးဌာန</h3>
        <img src="data:image/png;base64,{img_data}" class="logo-img">
    </div>
""", unsafe_allow_html=True)

st.markdown("<br><br><h4 style='text-align:center;'>၂၀၂၆ ခုနှစ် တက္ကသိုလ်ဝင်စာမေးပွဲ အောင်စာရင်းစစ်ဆေးရန်</h4>", unsafe_allow_html=True)

# Database
results_db = {
    "နပန ၉၃၃": "မောင်ဇော်ထက်ပိုင် အောင်မြင်ပါသည် (ဂုဏ်ထူး - မြန်မာစာ၊ အင်္ဂလိပ်စာ၊ သင်္ချာ၊ ဓာတု၊ ရူပ၊ ဇီဝ)",
    "နပန ၉၃၂": "မောင်စောရန်နိုင် အောင်မြင်ပါသည် (ဂုဏ်ထူး - သင်္ချာ၊ ဓာတု၊ ရူပ၊ ဇီဝ)",
    # လိုအပ်ပါက အောက်တွင် ဆက်ထည့်ပါ
    "နပန ၈၈၁": "မောင်ကောင်းခန့်ဟိန်းကြွယ် အောင်မြင်ပါသည် (ဂုဏ်ထူး - သင်္ချာ၊ ဓာတု၊ ရူပ၊ ဇီဝ)",
    "နပန ၉၈၂": "မောင်ခွန်ဘုန်းပြည့်အောင် အောင်မြင်ပါသည် (ဂုဏ်ထူး - သင်္ချာ၊ ရူပ)",
    "နပန ၈၉၉": "မောင်မြင့်မြတ်ကောင်းစံ အောင်မြင်ပါသည် (ဂုဏ်ထူး-သင်္ချာ၊ ဓာတု၊ ရူပ)",
    "နပန ၈၇၂": "မောင်အောင်တေဇကျော် အောင်မြင်ပါသည် (ဂုဏ်ထူး - ဓာတု၊ ရူပ၊ ဇီဝ)",
    "နပန ၉၁၂": "မောင်သန်းထိုက်ဇော် အောင်မြင်ပါသည် (ဂုဏ်ထူး - ဓာတု)",
    "နpန ၉၃၁": "မောင်ဘုန်းပြည့်နိုင် အောင်မြင်ပါသည် (ဂုဏ်ထူး - ရူပ၊ ဇီဝ)",
    "နပန ၉၈၁": "မောင်ဟိန်းထက်အောင် အောင်မြင်ပါသည် (ဂုဏ်ထူး - ဓာတု)",
    "နပန ၉၈၄": "မောင်လွင်မိုးအောင် အောင်မြင်ပါသည် (ဂုဏ်ထူး- သင်္ချာ၊ ရူပ၊ ဇီဝ)",
    "နပန ၉၂၄": "မောင်ဟိန်းလင်းထက် အောင်မြင်ပါသည် (ဂုဏ်ထူး- သင်္ချာ၊ ဓာတု)",
    "နပန ၉၄၃": "မောင်မင်းဆက်မော် အောင်မြင်ပါသည် (ဂုဏ်ထူး - ဓာတု)",
    "နပန ၈၈၈": "မောင်ချမ်းမြေ့ခိုင်ခန့် အောင်မြင်ပါသည် (ဂုဏ်ထူး - မြန်မာစာ၊ အင်္ဂလိပ်စာ၊ သင်္ချာ၊ ဓာတု၊ ရူပ၊ ဇီဝ)",
    "နပန ၉၁၃": "မောင်ဟိန်းမြတ်ဇော် အောင်မြင်ပါသည် (ဂုဏ်ထူး - ရူပ)",
    "နပန ၁၄၁၅": "မောင်တက်ကောင်းယံ အောင်မြင်ပါသည် (ဂုဏ်ထူး - ရူပ)",
    "နပန ၉၆၁": "မောင်လင်းထက်သျှံ အောင်မြင်ပါသည် (ဂုဏ်ထူး- ဓာတု၊ ဇီဝ)",
    "နပန ၉၂၂": "မောင်အောင်ထူးထက် အောင်မြင်ပါသည် (ဂုဏ်ထူး - ရူပ)",
    "နပန ၉၈၀": "မောင်သော်ဇင်အောင် အောင်မြင်ပါသည် (ဂုဏ်ထူး - သင်္ချာ၊ ဓာတု၊ ရူပ၊ ဇီဝ)",
    "နပန ၉၅၁": "မောင်အောင်မြင့်မြတ် အောင်မြင်ပါသည် (ဂုဏ်ထူး- သင်္ချာ၊ ရူပ)",
    "နပန ၉၅၀": "မောင်အောင်ကောင်းမြတ် အောင်မြင်ပါသည် (ဂုဏ်ထူး- သင်္ချာ၊ ဓာတု၊ ဇီဝ)",
    "နပန ၁၄၀၂": "မောင်ပြည့်ဖြိုးကျော် အောင်မြင်ပါသည် (ဂုဏ်ထူး- သင်္ချာ)",
    "နပန ၉၃၆": "မောင်ဇော်ထက်ပိုင် -၂ အောင်မြင်ပါသည် (ဂုဏ်ထူး - မြန်မာစာ၊ အင်္ဂလိပ်စာ၊ သင်္ချာ၊ ဓာတု၊ ရူပ၊ ဇီဝ)",
    "နပန ၉၇၁": "မောင်ခန့်မင်းသူ အောင်မြင်ပါသည် (ဂုဏ်ထူး - ဓာတု၊ ရူပ)",
    "နပန ၉၄၅":"မောင်အံ့မင်းခန့်မောင် အောင်မြင်ပါသည် (ဂုဏ်ထူး - သင်္ချာ၊ ဓာတု၊ ရူပ)",
    "နပန ၉၁၅": "မောင်ရဲရင့်ဇော် အောင်မြင်ပါသည် (ဂုဏ်ထူး - ဓာတု၊ ဇီဝ)",
    "နပန ၉၁၀": "မောင်ကောင်းခန့်ဇော် အောင်မြင်ပါသည် (ဂုဏ်ထူး - ရူပ)",
    "နပန ၉၂၈": "မောင်ဈာန်မင်းနေ အောင်မြင်ပါသည် (ဂုဏ်ထူး - သင်္ချာ၊ ရူပ၊ ဇီဝ)",
    "နပန ၈၆၉": "မောင်သန့်ဇင်အောင် အောင်မြင်ပါသည် (ဂုဏ်ထူး - မြန်မာစာ၊ သင်္ချာ၊ ဓာတု၊ ရူပ၊ ဇီဝ)",
    "နပန ၁၄၂၁": "မအိမ့်မှူးသက် အောင်မြင်ပါသည် (ဂုဏ်ထူး - ဓာတု၊ ရူပ၊ ဘောဂ)",
    "နပန ၉၇၆": "မောင်ထက်ဝေယံဟိန်း အောင်မြင်ပါသည် (ဂုဏ်ထူး - သင်္ချာ၊ ဓာတု၊ ရူပ)",
    "နပန ၉၂၅": "မမေသူမင်းထိုက် အောင်မြင်ပါသည် (ဂုဏ်ထူး - မြန်မာစာ၊ အင်္ဂလိပ်စာ၊ သင်္ချာ၊ ဓာတု၊ ရူပ၊ ဇီဝ)",
    "နပန ၁၆၈၅": "မငြိမ်းဆုခင် အောင်မြင်ပါသည် (ဂုဏ်ထူး - မြန်မာစာ၊ အင်္ဂလိပ်စာ၊ သင်္ချာ၊ ဓာတု၊ ရူပ၊ ဇီဝ)",
}

# Main Search Section
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    roll_number = st.text_input("ခုံအမှတ် ရိုက်ထည့်ပါ", placeholder="ဥပမာ - နပန ၀၀၁")

    if st.button("ရလဒ်ကို ကြည့်ရှုရန်"):
        st.session_state.submitted = False # အသစ်ရှာလျှင် အောင်မြင်ကြောင်းစာ ပျောက်သွားစေရန်
        if roll_number in results_db:
            st.markdown(f"<div class='result-success'>{results_db[roll_number]}</div>", unsafe_allow_html=True)
        else:
            st.error("ဤအောင်စာရင်းတွင် မတွေ့ရှိပါ။ သတင်းပို့ရန် အောက်ပါဖောင်ကို ဖြည့်ပါ။")
            
            # Form ကို Column ထဲမှာ ထည့်ခြင်း
            with st.form("report_form", clear_on_submit=True):
                st.subheader("သတင်းပို့ရန်")
                report_name = st.text_input("အမည်")
                report_roll = st.text_input("ခုံအမှတ်")
                if st.form_submit_button("ပေးပို့မည်"):
                    st.session_state.submitted = True

    # ပေးပို့ပြီးပါပြီ စာသားကို Form အပြင်ဘက်မှာ ပြပါ
    if st.session_state.submitted:
        st.success("သင်၏ အချက်အလက်ကို ပေးပို့ပြီးပါပြီ။")

# Footer
st.markdown("""
    <div class='footer'>All rights reserved. 2026 © Department of Myanmar Examinations, Ministry of Education.<br>
    System developed by Dr.NW</div>
""", unsafe_allow_html=True)