
import streamlit as st

# ---------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="LETTPLAY - Let's Play With Letters",
    page_icon="📖",
    layout="centered"
)

# ---------------------------------
# 2. COLOUR PALETTE
# ---------------------------------

CREAM = "#F8EDE5"
PINK = "#E9B9C5"
BEIGE = "#FFF4DF"
BROWN = "#59283D"
DARK = "#49202F"
ROSE = "#D58B9D"

BLUE = "#B9C9E8"
SKY = "#D5E4F2"
LAVENDER = "#B9A9D6"
LILAC = "#E4DDF0"
MATCHA = "#A8B89A"
SAGE = "#CFD9C4"
COCOA = "#755363"
BUTTER = "#F6E5A8"


# ---------------------------------
# 3. CUSTOM DESIGN (CSS)
# ---------------------------------
st.markdown("""

<style>

/* PAGE BACKGROUND */

.stApp {
    background-color: #F8EDE5;
    color: #49202F;
}

/* HEADER */

header {
    background: transparent !important;
}

/* HEADINGS */

h1, h2, h3 {
    color: #59283D !important;
    font-family: Georgia, serif;
}

p, label {
    color: #49202F;
}

/* TAGLINE */

.tagline {
    text-align: center;
    font-family: Georgia, serif;
    font-style: italic;
    font-size: 20px;
    color: #755363;
    margin-top: -20px;
    margin-bottom: 35px;
}

/* FLOATING LETTERS */

.floating {
    position: fixed;
    opacity: 0.30;
    font-size: 35px;
    pointer-events: none;
    z-index: 0;
    animation: float 7s ease-in-out infinite;
}

/* FLOATING LETTER POSITIONS */

.letter1 {
    top: 12%;
    left: 7%;
    color: #B9C9E8;
    font-family: Georgia, serif;
}

.letter2 {
    top: 32%;
    right: 8%;
    color: #B9A9D6;
    font-family: "Courier New", monospace;
    animation-delay: 2s;
}

.letter3 {
    bottom: 15%;
    left: 12%;
    color: #A8B89A;
    font-family: Georgia, serif;
    animation-delay: 4s;
}

.letter4 {
    bottom: 24%;
    right: 10%;
    color: #D58B9D;
    font-family: Georgia, serif;
    animation-delay: 1s;
}

.letter5 {
    top: 20%;
    left: 28%;
    color: #59283D;
    font-family: "Courier New", monospace;
    font-size: 25px;
    animation-delay: 3s;
}

.letter6 {
    top: 65%;
    right: 25%;
    color: #B9C9E8;
    font-family: Georgia, serif;
    font-style: italic;
    animation-delay: 5s;
}

.letter7 {
    top: 75%;
    left: 35%;
    color: #D58B9D;
    font-family: Georgia, serif;
    font-size: 42px;
    animation-delay: 2s;
}

.letter8 {
    top: 10%;
    right: 30%;
    color: #A8B89A;
    font-family: "Courier New", monospace;
    animation-delay: 4s;
}

.letter9 {
    top: 48%;
    left: 5%;
    color: #B9A9D6;
    font-family: Georgia, serif;
    font-style: italic;
    animation-delay: 1s;
}

.letter10 {
    bottom: 8%;
    right: 35%;
    color: #F2D27A;
    font-family: Georgia, serif;
    animation-delay: 3s;
}

.letter11 {
    top: 42%;
    right: 4%;
    color: #D58B9D;
    font-family: "Courier New", monospace;
    font-size: 28px;
    animation-delay: 5s;
}

.letter12 {
    bottom: 35%;
    left: 25%;
    color: #CFD9C4;
    font-family: Georgia, serif;
    font-style: italic;
    animation-delay: 2s;
}

/* FLOATING ANIMATION */

@keyframes float {
    0%, 100% {
        transform: translateY(0px) rotate(0deg);
    }
    50% {
        transform: translateY(-20px) rotate(12deg);
    }
}

/* BUTTONS */

div.stButton > button {
    background-color: #59283D !important;
    color: #FFF4DF !important;
    border: 2px solid #D58B9D !important;
    border-radius: 12px;
    padding: 12px 20px;
    font-family: Georgia, serif;
    font-weight: 600;
    transition: 0.3s;
}

div.stButton > button p {
    color: #FFF4DF !important;
}

div.stButton > button:hover {
    background-color: #D58B9D !important;
    color: #49202F !important;
    border: 2px solid #59283D !important;
}

div.stButton > button:hover p {
    color: #49202F !important;
}

/* TEXT INPUT BOXES */

div[data-testid="stTextInput"] input {
    background-color: #FFF4DF;
    border: 1px solid #D58B9D;
    border-radius: 10px;
    color: #49202F;
}

div[data-testid="stTextInput"] input:focus {
    border: 2px solid #B9A9D6;
    box-shadow: 0 0 5px #B9A9D6;
}

/* GAME CARDS */

.game-card {
    background: linear-gradient(
        135deg,
        #E9B9C5,
        #F8E7A1
    );
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    border: 1px solid #D58B9D;
    min-height: 155px;
}

/* MIRROR */

.mirror {
    width: 105px;
    height: 155px;
    border: 7px solid #59283D;
    border-radius: 55% 55% 45% 45%;
    background: linear-gradient(
        135deg,
        #E9B9C5,
        #B9A9D6,
        #FFF4DF
    );
    margin: 15px auto;
    box-shadow: 5px 7px 0px #F2D27A;
}

/* RESULT MESSAGE */

.result {
    background: linear-gradient(
        135deg,
        #E9B9C5,
        #E4DDF0
    );
    color: #49202F;
    padding: 18px;
    border-radius: 12px;
    text-align: center;
    font-size: 18px;
    margin-top: 15px;
    border: 1px solid #D58B9D;
}

/* STREAMLIT ALERTS */

div[data-testid="stAlert"] {
    border-radius: 12px;
}

.shuffle-demo {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 18px;
    margin: 35px auto 10px;
    flex-wrap: nowrap;
}

.word-tiles {
    display: flex;
    justify-content: center;
    gap: 6px;
    flex-shrink: 0;
}

.tile {
    display: inline-flex;
    justify-content: center;
    align-items: center;
    width: 48px;
    height: 60px;
    border-radius: 10px;
    font-family: Georgia, serif;
    font-size: 28px;
    font-weight: bold;
    color: #59283D;
    box-shadow: 3px 5px 0px #D8B9B7;
}

.tile1 { background: #E9B9C5; transform: rotate(-7deg); }
.tile2 { background: #DCD4F2; transform: rotate(5deg); }
.tile3 { background: #DCE8C8; transform: rotate(-4deg); }
.tile4 { background: #F8E7A1; transform: rotate(7deg); }

.shuffle-arrows {
    width: 95px;
    flex-shrink: 0;
}

.shuffle-arrows svg {
    width: 100%;
    overflow: visible;
}

.shuffle-caption {
    text-align: center;
    font-family: Georgia, serif;
    font-style: italic;
    color: #755363;
    font-size: 17px;
    margin: 15px 0 30px;
}

.pal-symbol {
    color: #59283D !important;
    -webkit-text-stroke: 1.3px #59283D;
    text-shadow:
        2px 2px 0px #E8C7D3,
        4px 4px 0px #D58B9D;
}

.ana-symbol {
    color: #59283D !important;
    -webkit-text-stroke: 1.3px #59283D;
    text-shadow:
        2px 2px 0px #DCD4F2,
        4px 4px 0px #C4B6E8;
}
/* Hide Streamlit toolbar and header controls */
[data-testid="stToolbar"],
[data-testid="stHeaderActionElements"],
[data-testid="stDecoration"],
.stDeployButton {
    display: none !important;
}

/* Hide GitHub and menu controls */
header [data-testid="stToolbar"] {
    visibility: hidden !important;
}
</style>


<div class="floating letter1">A</div>
<div class="floating letter2">M</div>
<div class="floating letter3">P</div>
<div class="floating letter4">R</div>
<div class="floating letter5">L</div>
<div class="floating letter6">S</div>
<div class="floating letter7">E</div>
<div class="floating letter8">T</div>
<div class="floating letter9">C</div>
<div class="floating letter10">O</div>
<div class="floating letter11">Y</div>
<div class="floating letter12">B</div><div class="floating" style="top: 5%; left: 48%; color: #D58B9D; font-size: 27px; font-style: italic; animation-delay: 2s;">V</div>

<div class="floating" style="top: 25%; left: 18%; color: #A8B89A; font-size: 42px; animation-delay: 4s;">D</div>

<div class="floating" style="top: 55%; left: 8%; color: #B9C9E8; font-size: 30px; animation-delay: 1s;">K</div>

<div class="floating" style="top: 82%; left: 55%; color: #B9A9D6; font-size: 38px; font-style: italic; animation-delay: 3s;">W</div>

<div class="floating" style="top: 15%; right: 5%; color: #59283D; font-size: 24px; animation-delay: 5s;">F</div>

<div class="floating" style="top: 72%; right: 7%; color: #A8B89A; font-size: 44px; animation-delay: 2s;">G</div>

<div class="floating" style="top: 38%; left: 32%; color: #D58B9D; font-size: 25px; animation-delay: 4s;">H</div>

<div class="floating" style="top: 90%; right: 45%; color: #B9C9E8; font-size: 32px; font-style: italic; animation-delay: 1s;">J</div>

<div class="floating" style="top: 60%; right: 18%; color: #B9A9D6; font-size: 40px; animation-delay: 3s;">N</div>

<div class="floating" style="top: 8%; left: 82%; color: #A8B89A; font-size: 29px; animation-delay: 5s;">Q</div>

<div class="floating" style="top: 88%; left: 8%; color: #59283D; font-size: 35px; font-style: italic; animation-delay: 2s;">U</div>

<div class="floating" style="top: 45%; right: 35%; color: #D58B9D; font-size: 28px; animation-delay: 4s;">Z</div>

<div class="floating" style="top: 3%; left: 20%; color: #B9A9D6; font-size: 32px; animation-delay: 1s;">X</div>

<div class="floating" style="top: 18%; left: 58%; color: #A8B89A; font-size: 26px; animation-delay: 3s;">I</div>

<div class="floating" style="top: 30%; left: 3%; color: #D58B9D; font-size: 38px; animation-delay: 5s;">E</div>

<div class="floating" style="top: 40%; left: 85%; color: #B9C9E8; font-size: 31px; animation-delay: 2s;">A</div>

<div class="floating" style="top: 52%; left: 45%; color: #59283D; font-size: 24px; animation-delay: 4s;">M</div>

<div class="floating" style="top: 68%; left: 30%; color: #B9A9D6; font-size: 42px; animation-delay: 1s;">R</div>

<div class="floating" style="top: 78%; left: 75%; color: #D58B9D; font-size: 29px; animation-delay: 3s;">S</div>

<div class="floating" style="top: 92%; left: 38%; color: #A8B89A; font-size: 35px; animation-delay: 5s;">T</div>

<div class="floating" style="top: 12%; left: 92%; color: #B9C9E8; font-size: 40px; animation-delay: 2s;">P</div>

<div class="floating" style="top: 25%; left: 42%; color: #D58B9D; font-size: 27px; animation-delay: 4s;">L</div>

<div class="floating" style="top: 48%; left: 70%; color: #A8B89A; font-size: 34px; animation-delay: 1s;">C</div>

<div class="floating" style="top: 58%; left: 92%; color: #B9A9D6; font-size: 25px; animation-delay: 3s;">O</div>

<div class="floating" style="top: 72%; left: 4%; color: #59283D; font-size: 37px; animation-delay: 5s;">B</div>

<div class="floating" style="top: 85%; left: 88%; color: #B9C9E8; font-size: 30px; animation-delay: 2s;">D</div>

<div class="floating" style="top: 35%; left: 65%; color: #B9A9D6; font-size: 43px; animation-delay: 4s;">G</div>

<div class="floating" style="top: 5%; left: 70%; color: #D58B9D; font-size: 28px; animation-delay: 1s;">N</div>

<div class="floating" style="top: 12%; left: 38%; color: #F2D27A; font-size: 35px; animation-delay: 2s;">V</div>

<div class="floating" style="top: 68%; left: 28%; color: #F8E7A1; font-size: 40px; animation-delay: 4s;">D</div>

<div class="floating" style="top: 35%; right: 12%; color: #F2D27A; font-size: 29px; animation-delay: 1s;">K</div>


""", unsafe_allow_html=True)


# ---------------------------------
# 4. PALINDROME FUNCTION
# ---------------------------------

def is_palindrome(word):
    w = word.strip().lower()
    r = w[::-1]

    if w == r:
        return True
    else:
        return False


# ---------------------------------
# 5. ANAGRAM FUNCTION
# ---------------------------------

def are_anagrams(word1, word2):
    w1 = word1.strip().lower()
    w2 = word2.strip().lower()

    if sorted(w1) == sorted(w2):
        return True
    else:
        return False

#--------------------------------
# * BACKGROUND COLOUR FUNCTION
#--------------------------------

def show_message(message, bg_color):
    st.markdown(
        f"""
        <div style="
            background-color: {bg_color};
            color: #49202F;
            padding: 14px;
            border-radius: 10px;
            text-align: center;
            border: 1px solid #D58B9D;
            font-size: 14px;
        ">
            {message}
        </div>
        """,
        unsafe_allow_html=True
    )


# ---------------------------------
# 6. SCREEN NAVIGATION
# ---------------------------------

if "page" not in st.session_state:
    st.session_state.page = "home"


# ---------------------------------
# 7. HOME SCREEN
# ---------------------------------

if st.session_state.page == "home":

    st.markdown(
        "<h1 style='text-align:center; font-size:65px;'>lettplay.</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p class='tagline'>let's play with letters.</p>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h3 style='text-align:center;'>A little world of words awaits you.</h3>",
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="game-card">
            <h2 class="pal-symbol">⟲</h2>
            <h3>Palindrome</h3>
            <p>Words that read the same both ways.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Explore Palindrome", use_container_width=True):
            st.session_state.page = "palindrome"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="game-card">
            <h2 class="ana-symbol">⤨</h2>
            <h3>Anagram</h3>
            <p>Rearrange letters and discover new words.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Explore Anagram", use_container_width=True):
            st.session_state.page = "anagram"
            st.rerun()

    st.write("")
    st.markdown(
        "<p style='text-align:center; color:#755044;'>"
        "Made for curious minds and word lovers ♡"
        "</p>",
        unsafe_allow_html=True
    )


# ---------------------------------
# 8. PALINDROME SCREEN
# ---------------------------------

elif st.session_state.page == "palindrome":

    if st.button("← Back to Home"):
        st.session_state.page = "home"
        st.rerun()

    st.title("The Mirror of Words")

    st.markdown(
    "<div class='mirror'></div>",
    unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;'>"
        "A palindrome is a word that reads the same "
        "forwards and backwards."
        "</p>",
        unsafe_allow_html=True
    )

    word = st.text_input(
        "Enter a word:",
        placeholder="Try racecar..."
    )

    if st.button("Check Palindrome", use_container_width=True):

        if word.strip() == "":
            show_message("Please enter a word first.", "#F8E7A1")

        elif is_palindrome(word):
            show_message("It's a palindrome! The mirror agrees ♡", "#DCE8D5")

        else:
             show_message("Not a palindrome. Try another word!", "#E8DDF2")


# ---------------------------------
# 9. ANAGRAM SCREEN
# ---------------------------------

elif st.session_state.page == "anagram":

    if st.button("← Back to Home"):
        st.session_state.page = "home"
        st.rerun()

    st.title("The Letter Shuffle")

    st.markdown(
        "<p style='text-align:center;'>"
        "Anagrams are words made using the same letters "
        "in a different arrangement."
        "</p>",
        unsafe_allow_html=True
    )

    
    st.markdown("""
<div class="shuffle-demo">
<div class="word-tiles">
<span class="tile tile1">B</span>
<span class="tile tile2">A</span>
<span class="tile tile3">K</span>
<span class="tile tile4">E</span>
</div>

<div class="shuffle-arrows">
<svg viewBox="0 0 120 90" xmlns="http://www.w3.org/2000/svg">
<defs>
<marker id="right-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto">
<path d="M0,0 L6,3 L0,6" fill="#59283D"/>
</marker>
<marker id="left-arrow" markerWidth="7" markerHeight="7"
        refX="5" refY="3" orient="auto">
    <path d="M0,0 L6,3 L0,6 Z" fill="#59283D"/>
</marker>
</defs>
<path d="M10 30 Q60 0 110 30" fill="none" stroke="#59283D" stroke-width="3" marker-end="url(#right-arrow)"/>
<path d="M110 60 Q60 90 10 60" fill="none" stroke="#59283D" stroke-width="3" marker-end="url(#left-arrow)"/>
</svg>
</div>

<div class="word-tiles">
<span class="tile tile4">B</span>
<span class="tile tile3">E</span>
<span class="tile tile2">A</span>
<span class="tile tile1">K</span>
</div>
</div>

<p class="shuffle-caption">
Same letters, a different arrangement.
</p>
    """, unsafe_allow_html=True)


    word1 = st.text_input(
        "Enter the first word:",
        placeholder="Example: listen"
    )

    word2 = st.text_input(
        "Enter the second word:",
        placeholder="Example: silent"
    )

    if st.button("Check Anagram", use_container_width=True):

        
        if word1.strip() == "" or word2.strip() == "":
            show_message("Please enter both words.", "#F8E7A1")

        elif are_anagrams(word1, word2):
            show_message("It's an anagram! The letters match ♡", "#DCE8D5")

        else:
            show_message("These words are not anagrams. Try again!", "#E8DDF2")




# ---------------------------------
# 10. FOOTER
# ---------------------------------

st.markdown("---")

st.markdown(
    "<p style='text-align:center; color:#755044; "
    "font-family:Georgia;'>lettplay. — let's play with letters.</p>",
    unsafe_allow_html=True
)

