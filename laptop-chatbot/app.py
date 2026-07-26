import random
import re
import difflib

import streamlit as st

# =========================================================
# Laptop Info Chatbot — Streamlit version
# (ported from the 2ndLBot notebook logic)
# =========================================================

st.set_page_config(page_title="Laptop Info Chatbot", page_icon="💻")

# 1. Basic conversational responses
responses = {
    "greetings": [
        "Hello! How can I help you with your laptop today?",
        "Hi there! Ask me about GPUs, CPUs, or laptop specs.",
        "Hey! Ready to talk laptop specs?"
    ],
    "help": [
        "You can ask me things like 'what can an RTX40 do' or 'is i5 good for gaming'.",
        "Try telling me your GPU and CPU, like 'I have RTX40 and Ryzen7', and I'll tell you what your laptop can handle.",
        "I can talk about GPUs, CPUs, RAM, storage, displays, battery life, gaming performance, price, brands, and recommendations."
    ],
    "how are you": [
        "I'm just a chatbot, but I'm running smoothly! How can I help?",
        "Doing great, thanks for asking! What laptop specs do you want to know about?"
    ],
    "goodbye": [
        "Goodbye! Have a great day.",
        "See you later!",
        "Bye! Come back if you have more laptop questions."
    ],
    "thank": [
        "You're welcome!",
        "No problem at all!",
        "Anytime, happy to help!"
    ],
    "processor": [
        "The processor (CPU) handles the general computing tasks of your laptop, like running apps and multitasking.",
        "Tell me your specific CPU (e.g. i5, i7, Ryzen7) and I can tell you exactly what it's good for.",
        "A stronger processor means smoother multitasking and better performance in CPU-heavy tasks like compiling code or 3D rendering."
    ],
    "ram": [
        "8GB RAM is fine for browsing and office work, 16GB is the sweet spot for gaming and multitasking, and 32GB+ is great for heavy content creation or virtual machines.",
        "More RAM lets you keep more apps and browser tabs open at once without slowdown.",
        "If you do video editing, 3D work, or run multiple VMs, aim for 32GB or more."
    ],
    "storage": [
        "An SSD (especially NVMe) will make your laptop boot and load programs much faster than a traditional HDD.",
        "For gaming and creative work, 512GB-1TB of SSD storage is a comfortable amount these days.",
        "HDDs offer more storage per dollar but are much slower — best paired with an SSD for your OS and apps."
    ],
    "gpu": [
        "The GPU (graphics card) handles rendering for games, video editing, and other graphics-heavy tasks.",
        "Tell me your specific GPU (e.g. RTX40, RX7000) and I'll tell you exactly what it can handle.",
        "A stronger GPU means higher frame rates in games and faster rendering in creative apps."
    ],
    "display": [
        "For gaming, a higher refresh rate (120Hz+) makes motion feel much smoother.",
        "Higher resolution (1440p, 4K) gives sharper detail but needs a stronger GPU to drive it well.",
        "For color-accurate creative work, look for good sRGB/DCI-P3 coverage on the panel."
    ],
    "battery": [
        "Gaming laptops tend to have shorter battery life (2-5 hours) under heavy load due to their powerful GPUs and CPUs.",
        "For all-day battery life, look at thinner ultrabooks rather than gaming laptops.",
        "Battery life varies a lot based on screen brightness, resolution, and what you're running."
    ],
    "gaming": [
        "Gaming performance depends mostly on your GPU, with your CPU and RAM playing supporting roles.",
        "Tell me your GPU and CPU together (e.g. 'RTX40 and Ryzen7') and I'll give you a full verdict on your gaming setup.",
        "For smooth 1080p gaming you'll generally want at least an RTX30-tier GPU; for 1440p/4K, aim for RTX40 or higher."
    ],
    "price": [
        "Laptop prices vary a lot based on GPU/CPU tier, RAM, storage, and display quality.",
        "Budget laptops usually use entry-level GPUs like the GTX series, while premium ones use RTX40/50 or RX7000/9000 tiers.",
        "If budget is tight, prioritize the GPU first since it has the biggest impact on gaming and creative performance."
    ],
    "brand": [
        "Popular laptop brands include ASUS, Lenovo, Dell, HP, Acer, MSI, Razer, and Apple.",
        "Different brands often use the same core CPUs/GPUs but differ in build quality, cooling, and software.",
        "Gaming-focused brands like ASUS ROG, MSI, and Razer tend to have better cooling for sustained performance."
    ],
    "recommendation": [
        "Tell me your GPU and CPU (e.g. 'I have RTX40 and Ryzen7') and I'll give you a tailored recommendation.",
        "For gaming, prioritize the GPU. For productivity and multitasking, prioritize the CPU and RAM. For general use, a balanced mid-range setup is usually best.",
        "If you tell me your budget or main use case (gaming, editing, office work), I can point you toward the right specs."
    ]
}

# 2. GPU recommendations
gpu_recommendations = {
    "GTX": [
        "Your PC can only handle lite gaming and everyday tasks related to document creation",
        "It won't be able to handle high end gaming tasks, only casual gaming or work",
        "Good GPU, enough for day to day task completion"
    ],
    "RTX30": [
        "Your PC can handle lite to medium gaming and a little bit of video editing",
        "Good for 1080p to 1440p gaming at decent settings",
        "Can handle some content creation tasks like photo editing and light video rendering"
    ],
    "RTX40": [
        "Your PC can handle high end gaming at 1440p and even 4K on select titles",
        "Great for heavy video editing, 3D rendering, and streaming while gaming",
        "Supports ray tracing and DLSS for smoother, more realistic visuals",
        "Well suited for AI/ML workloads and other GPU-intensive creative tasks"
    ],
    "RTX50": [
        "Your PC is built for top tier 4K and high refresh rate gaming",
        "Handles the most demanding AAA titles at max settings with ease",
        "Excellent for professional workloads like 3D rendering, video production, and AI model training",
        "Future-proofed for upcoming games and software for years to come"
    ],
    "RX6000": [
        "Your PC handles solid 1080p to 1440p gaming with good frame rates",
        "Decent ray tracing support, though not as strong as Nvidia's equivalent tier",
        "Good for casual content creation like photo editing and basic video work",
        "Great value option for gamers on a budget"
    ],
    "RX7000": [
        "Your PC can handle high refresh rate 1440p gaming and entry level 4K",
        "Improved ray tracing performance and better efficiency over previous gen",
        "Handles video editing and streaming while gaming without much trouble",
        "Solid choice for both competitive and AAA gaming"
    ],
    "RX9000": [
        "Your PC is built for high end 4K gaming with high frame rates",
        "Strong ray tracing and upscaling performance, closing the gap with Nvidia's top tier",
        "Great for professional workloads like video production and 3D rendering",
        "A powerful all-rounder for gaming, streaming, and content creation"
    ]
}

# 3. CPU recommendations
cpu_recommendations = {
    "i3": [
        "Your CPU is suited for basic tasks like browsing, document editing, and streaming videos",
        "Can handle light multitasking but may struggle under heavier workloads",
        "Good for casual gaming at lower settings, not ideal for demanding titles",
        "Best suited for everyday office and student use"
    ],
    "i5": [
        "Your CPU offers a solid balance of performance for gaming and productivity",
        "Handles multitasking well, including multiple browser tabs and background apps",
        "Great for mid to high end gaming when paired with a good GPU",
        "Capable of handling moderate video editing and content creation tasks"
    ],
    "i7": [
        "Your CPU can handle demanding multitasking and heavier workloads with ease",
        "Great for high end gaming, streaming, and content creation simultaneously",
        "Well suited for video editing, 3D rendering, and software development",
        "A strong choice for professionals and enthusiasts alike"
    ],
    "i9": [
        "Your CPU is built for top tier performance across gaming and professional work",
        "Handles the most demanding multitasking, rendering, and compilation workloads with ease",
        "Excellent for 4K video editing, 3D modeling, and heavy content creation",
        "Ideal for power users, streamers, and professionals who need maximum performance"
    ],
    "Ryzen5": [
        "Your CPU delivers strong performance for gaming and everyday productivity",
        "Handles multitasking well, including multiple applications running at once",
        "Great value option for gamers who also do light content creation",
        "Solid choice for both work and play without breaking the bank"
    ],
    "Ryzen7": [
        "Your CPU handles demanding games and heavier multitasking with ease",
        "Great for streaming while gaming, and moderate to heavy video editing",
        "Well suited for content creators and developers needing extra processing power",
        "A strong all-rounder for performance focused users"
    ],
    "Ryzen9": [
        "Your CPU is built for the most demanding gaming and professional workloads",
        "Handles heavy multitasking, 4K video editing, and 3D rendering with ease",
        "Excellent for streamers, content creators, and power users alike",
        "Comparable to top tier Intel i9 performance for both gaming and productivity"
    ]
}

# 4. Rank tables for bottleneck verdicts
gpu_rank = {
    "GTX": 1,
    "RTX30": 2, "RX6000": 2,
    "RTX40": 3, "RX7000": 3,
    "RTX50": 4, "RX9000": 4
}

cpu_rank = {
    "i3": 1, "Ryzen5": 1,
    "i5": 2, "Ryzen7": 2,
    "i7": 3,
    "i9": 4, "Ryzen9": 4
}


def get_verdict(gpu_r, cpu_r):
    diff = gpu_r - cpu_r
    if diff >= 2:
        return "Your CPU may bottleneck this GPU — consider a stronger processor to fully utilize its power."
    elif diff <= -2:
        return "Your GPU may bottleneck this CPU — consider a stronger graphics card to match its performance."
    elif diff == 0:
        return "Great balance between CPU and GPU — well matched for smooth overall performance."
    else:
        return "Slightly uneven pairing, but still a solid and usable combination."


# 5. Whole-word aware keyword matching (avoids "hi" matching inside "something", etc.)
def _tokenize(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def has_keyword(text, phrase):
    if " " in phrase:
        return phrase in text
    return phrase in _tokenize(text)


def any_keyword(text, phrases):
    return any(has_keyword(text, p) for p in phrases)


def find_gpu(text):
    if "gtx" in text:
        return "GTX"
    elif "rtx 30" in text or "rtx30" in text:
        return "RTX30"
    elif "rtx 40" in text or "rtx40" in text:
        return "RTX40"
    elif "rtx 50" in text or "rtx50" in text:
        return "RTX50"
    elif "rx 6000" in text or "rx6000" in text:
        return "RX6000"
    elif "rx 7000" in text or "rx7000" in text:
        return "RX7000"
    elif "rx 9000" in text or "rx9000" in text:
        return "RX9000"
    return None


def find_cpu(text):
    if "ryzen 5" in text or "ryzen5" in text:
        return "Ryzen5"
    elif "ryzen 7" in text or "ryzen7" in text:
        return "Ryzen7"
    elif "ryzen 9" in text or "ryzen9" in text:
        return "Ryzen9"
    elif "i3" in text:
        return "i3"
    elif "i5" in text:
        return "i5"
    elif "i7" in text:
        return "i7"
    elif "i9" in text:
        return "i9"
    return None


topic_keywords = {
    "processor": ["processor", "cpu", "chip"],
    "ram": ["ram", "memory"],
    "storage": ["storage", "ssd", "hdd", "hard drive", "disk"],
    "gpu": ["gpu", "graphics card", "graphics"],
    "display": ["display", "screen", "monitor", "resolution", "refresh rate"],
    "battery": ["battery", "battery life"],
    "gaming": ["gaming", "games", "fps"],
    "price": ["price", "cost", "budget"],
    "brand": ["brand", "manufacturer"],
    "recommendation": ["recommendation", "recommend", "suggest", "suggestion"]
}

_all_keywords = []
for _group in topic_keywords.values():
    _all_keywords.extend(_group)
_all_keywords.extend(["hi", "hello", "hey", "sup", "yo", "help", "bye", "goodbye",
                       "see you", "thank", "how are you"])


def chatbot_response(user_input):
    text = user_input.lower()

    gpu_found = find_gpu(text)
    cpu_found = find_cpu(text)

    if gpu_found and cpu_found:
        gpu_note = random.choice(gpu_recommendations[gpu_found])
        cpu_note = random.choice(cpu_recommendations[cpu_found])
        verdict = get_verdict(gpu_rank[gpu_found], cpu_rank[cpu_found])
        return f"**GPU ({gpu_found}):** {gpu_note}\n\n**CPU ({cpu_found}):** {cpu_note}\n\n**Verdict:** {verdict}"

    if any_keyword(text, ["hi", "hello", "hey", "sup", "yo"]):
        return random.choice(responses["greetings"])

    elif has_keyword(text, "help"):
        return random.choice(responses["help"])

    elif has_keyword(text, "how are you"):
        return random.choice(responses["how are you"])

    elif any_keyword(text, ["bye", "goodbye", "see you"]):
        return random.choice(responses["goodbye"])

    elif any_keyword(text, ["thank", "thanks", "thankyou"]):
        return random.choice(responses["thank"])

    elif any_keyword(text, topic_keywords["processor"]):
        return random.choice(responses["processor"])

    elif any_keyword(text, topic_keywords["ram"]):
        return random.choice(responses["ram"])

    elif any_keyword(text, topic_keywords["storage"]):
        return random.choice(responses["storage"])

    elif any_keyword(text, topic_keywords["gpu"]):
        return random.choice(responses["gpu"])

    elif any_keyword(text, topic_keywords["display"]):
        return random.choice(responses["display"])

    elif any_keyword(text, topic_keywords["battery"]):
        return random.choice(responses["battery"])

    elif any_keyword(text, topic_keywords["gaming"]):
        return random.choice(responses["gaming"])

    elif any_keyword(text, topic_keywords["price"]):
        return random.choice(responses["price"])

    elif any_keyword(text, topic_keywords["brand"]):
        return random.choice(responses["brand"])

    elif any_keyword(text, topic_keywords["recommendation"]):
        return random.choice(responses["recommendation"])

    elif gpu_found:
        return random.choice(gpu_recommendations[gpu_found])

    elif cpu_found:
        return random.choice(cpu_recommendations[cpu_found])

    else:
        words = _tokenize(text)
        for word in words:
            close = difflib.get_close_matches(word, _all_keywords, n=1, cutoff=0.8)
            if close:
                return chatbot_response(close[0])
        return ("Sorry, I don't fully understand. Try asking about GPU, CPU, RAM, storage, "
                "display, battery, gaming, price, brand, or recommendations — "
                "or tell me your specs like 'I have RTX40 and Ryzen7'.")


# =========================================================
# Streamlit UI
# =========================================================

st.title("💻 Laptop Info Chatbot")
st.caption("Ask about GPUs, CPUs, RAM, storage, gaming performance, and more — "
           "or tell me your specs like *'I have RTX40 and Ryzen7'*.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Welcome to the Laptop Info Chatbot! Ask me anything about laptop specs."}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    reply = chatbot_response(prompt)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)

with st.sidebar:
    st.header("About")
    st.write(
        "This chatbot gives quick guidance on laptop GPUs, CPUs, RAM, storage, "
        "displays, battery life, gaming performance, price, and brands."
    )
    if st.button("Clear chat"):
        st.session_state.messages = [
            {"role": "assistant", "content": "Chat cleared. Ask me anything about laptop specs!"}
        ]
        st.rerun()
