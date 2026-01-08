import streamlit as st
import random

# ============================================
# PAGE CONFIGURATION
# ============================================

st.set_page_config(
    page_title="Can't Guess My Password Generator",
    page_icon="🔐",
    layout="centered"
)

# ============================================
# CUSTOM CSS
# ============================================

st.markdown("""
<style>
    .main-title {
        text-align: center;
        color: #4CAF50;
        font-size: 3rem;
        margin-bottom: 10px;
    }
    .subtitle {
        text-align: center;
        color: #888;
        font-size: 1.2rem;
        margin-bottom: 30px;
    }
    .password-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        margin: 30px 0;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }
    .password-text {
        font-family: 'Courier New', monospace;
        font-size: 2rem;
        color: white;
        font-weight: bold;
        word-wrap: break-word;
        letter-spacing: 2px;
    }
    .copy-button {
        background-color: #4CAF50;
        color: white;
        padding: 10px 20px;
        border: none;
        border-radius: 5px;
        cursor: pointer;
        font-size: 1rem;
        margin-top: 15px;
    }
    .strength-meter {
        height: 20px;
        border-radius: 10px;
        margin: 20px 0;
        background-color: #e0e0e0;
        overflow: hidden;
    }
    .strength-fill {
        height: 100%;
        transition: width 0.3s ease;
    }
    .code-section {
        background-color: #1e1e1e;
        border-radius: 8px;
        padding: 20px;
        margin-top: 30px;
        font-family: 'Courier New', monospace;
        font-size: 0.85rem;
        color: #d4d4d4;
        overflow-x: auto;
    }
    .code-header {
        background-color: #2d2d2d;
        padding: 10px;
        border-radius: 8px 8px 0 0;
        color: #cccccc;
        font-family: 'Courier New', monospace;
        margin-top: 30px;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# ORIGINAL PYTHON CODE (for display)
# ============================================

ORIGINAL_CODE = '''import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the Can't Guess My Password Generator!")
nr_letters = int(input("How many letters would you like in your password?\\n"))
nr_symbols = int(input(f"How many symbols would you like?\\n"))
nr_numbers = int(input(f"How many numbers would you like?\\n"))

let_list = []
sym_list = []
num_list = []

for x in range(1,(nr_letters + 1)):
    let_list.append(random.choice(letters))
    x += 1
for y in range(1,(nr_symbols + 1)):
    sym_list.append(random.choice(symbols))
    y += 1
for z in range(1,(nr_numbers + 1)):
    num_list.append(random.choice(numbers))
    z += 1

final_list = let_list + sym_list + num_list
random.shuffle(final_list)
mixed_list = final_list

print(f"your password is {''.join(mixed_list)}")'''

# ============================================
# PASSWORD GENERATION LOGIC (EXACT SAME AS MY PYTHON)
# ============================================

def generate_password(nr_letters, nr_symbols, nr_numbers):
    """Generate password using exact same logic as original code"""
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
    
    # Same exact logic as original
    let_list = []
    sym_list = []
    num_list = []
    
    for x in range(1, (nr_letters + 1)):
        let_list.append(random.choice(letters))
        x += 1
    
    for y in range(1, (nr_symbols + 1)):
        sym_list.append(random.choice(symbols))
        y += 1
    
    for z in range(1, (nr_numbers + 1)):
        num_list.append(random.choice(numbers))
        z += 1
    
    final_list = let_list + sym_list + num_list
    random.shuffle(final_list)
    mixed_list = final_list
    
    return ''.join(mixed_list)

def calculate_strength(nr_letters, nr_symbols, nr_numbers):
    """Calculate password strength"""
    total_chars = nr_letters + nr_symbols + nr_numbers
    
    # Strength calculation
    strength = 0
    if total_chars >= 12:
        strength += 40
    elif total_chars >= 8:
        strength += 20
    
    if nr_symbols > 0:
        strength += 20
    if nr_numbers > 0:
        strength += 20
    if nr_letters > 0:
        strength += 20
    
    return min(strength, 100)

def get_strength_color(strength):
    """Get color based on strength"""
    if strength >= 80:
        return "#4CAF50"  # Green
    elif strength >= 60:
        return "#FFC107"  # Yellow
    else:
        return "#f44336"  # Red

def get_strength_label(strength):
    """Get label based on strength"""
    if strength >= 80:
        return "Strong 💪"
    elif strength >= 60:
        return "Medium 👍"
    else:
        return "Weak ⚠️"

# ============================================
# SESSION STATE
# ============================================

if 'generated_password' not in st.session_state:
    st.session_state.generated_password = None
if 'password_copied' not in st.session_state:
    st.session_state.password_copied = False

# ============================================
# MAIN APP
# ============================================

def main():
    # Header
    st.markdown("<h1 class='main-title'>🔐 Can't Guess My Password Generator</h1>", unsafe_allow_html=True)
    st.markdown("<p class='subtitle'>Create secure passwords with customizable complexity</p>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Input Section
    st.markdown("### ⚙️ Password Configuration")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        nr_letters = st.number_input(
            "🔤 Letters",
            min_value=0,
            max_value=50,
            value=8,
            step=1,
            help="Number of letters (a-z, A-Z)"
        )
    
    with col2:
        nr_symbols = st.number_input(
            "🔣 Symbols",
            min_value=0,
            max_value=20,
            value=2,
            step=1,
            help="Number of symbols (!, #, $, etc.)"
        )
    
    with col3:
        nr_numbers = st.number_input(
            "🔢 Numbers",
            min_value=0,
            max_value=20,
            value=2,
            step=1,
            help="Number of digits (0-9)"
        )
    
    # Generate Button
    col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
    with col_btn2:
        if st.button("🎲 Generate Password", use_container_width=True, type="primary"):
            if nr_letters + nr_symbols + nr_numbers == 0:
                st.error("❌ Please select at least one character type!")
            else:
                st.session_state.generated_password = generate_password(nr_letters, nr_symbols, nr_numbers)
                st.session_state.password_copied = False
    
    # Display Password
    if st.session_state.generated_password:
        st.markdown("---")
        
        # Password Display
        st.markdown(f"""
        <div class='password-box'>
            <p style='color: #ddd; margin-bottom: 10px;'>Your Generated Password:</p>
            <p class='password-text'>{st.session_state.generated_password}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Copy Button
        col_copy1, col_copy2, col_copy3 = st.columns([1, 1, 1])
        with col_copy2:
            if st.button("📋 Copy to Clipboard", use_container_width=True):
                st.session_state.password_copied = True
                st.success("✅ Password copied!")
        
        # Show password to copy (for manual copy)
        with st.expander("📝 Manual Copy"):
            st.code(st.session_state.generated_password, language=None)
        
        # Strength Meter
        strength = calculate_strength(nr_letters, nr_symbols, nr_numbers)
        strength_color = get_strength_color(strength)
        strength_label = get_strength_label(strength)
        
        st.markdown("### 📊 Password Strength")
        st.markdown(f"""
        <div class='strength-meter'>
            <div class='strength-fill' style='width: {strength}%; background-color: {strength_color};'></div>
        </div>
        <p style='text-align: center; font-size: 1.2rem;'>{strength_label} ({strength}%)</p>
        """, unsafe_allow_html=True)
        
        # Password Info
        col_info1, col_info2, col_info3 = st.columns(3)
        with col_info1:
            st.metric("Total Characters", nr_letters + nr_symbols + nr_numbers)
        with col_info2:
            st.metric("Character Types", sum([nr_letters > 0, nr_symbols > 0, nr_numbers > 0]))
        with col_info3:
            st.metric("Complexity", strength_label.split()[0])
    
    st.markdown("---")
    
    # ============================================
    # TIPS SECTION
    # ============================================
    
    st.markdown("## 💡 Password Tips")
    col_tip1, col_tip2 = st.columns(2)
    
    with col_tip1:
        st.markdown("""
        **✅ Do:**
        - Use at least 12 characters
        - Mix letters, numbers, and symbols
        - Use different passwords for each account
        - Store passwords in a password manager
        """)
    
    with col_tip2:
        st.markdown("""
        **❌ Don't:**
        - Use personal information
        - Reuse passwords
        - Share passwords
        - Use common patterns (123, abc)
        """)
    
    st.markdown("---")

    # ============================================
    # YOUTUBE
    # ============================================

    # Embedded YouTube video
    st.markdown("## 🎥 Day 5 / 100 Days Coding")
    st.markdown("""
    <div style="display: flex; justify-content: center; margin: 20px 0;">
        <iframe width="560" height="315"
        src="https://www.youtube.com/embed/WeWDE-ah-s8?si=Rp71SZKxao3VyWL-" 
        title="YouTube video player" frameborder="0" 
        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
        referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    
    # ============================================
    # ORIGINAL CODE VIEWER
    # ============================================
    
    st.markdown("## 🧑🏾‍💻 Original Python Code")
    st.markdown("**Day 5 Project:** Password generator using lists, loops, and random module")
    
    st.markdown('<div class="code-header">📄 password-generator.py</div>', unsafe_allow_html=True)
    st.code(ORIGINAL_CODE, language='python')
    
    # ============================================
    # PROJECT INFO
    # ============================================
    
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### 🎯 Learning Goals")
        st.markdown("""
        - Lists and arrays
        - For loops with range
        - Random module usage
        - String manipulation
        """)
    
    with col2:
        st.markdown("### 🛠️ Technologies")
        st.markdown("""
        - Python 3.12
        - Streamlit
        - Random module
        - Custom CSS
        """)
    
    with col3:
        st.markdown("### 📅 Project Details")
        st.markdown("""
        - **Day:** 5 of 100
        - **Date:** December 2025
        - **Focus:** Lists & Loops
        - **Type:** Utility Tool
        """)

if __name__ == "__main__":
    main()
