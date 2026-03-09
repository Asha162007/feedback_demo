
  #importing
import streamlit as st
import time
import pandas as pd
import plotly.express as px
import re




#Page config
st.set_page_config("feedback Trends.com",
                   page_icon=":cyclone:",
                   layout="wide",
                   initial_sidebar_state="expanded",
                   menu_items={
                       'Get Help' : 'https://gudlavalleru.packetprep.com/',
                       'Report a bug': "https://packetprep.com/",
                        'About': "#GEC LMS and TMS"
                     })


#title
st.title(":red[|] :blue[Feedback] :green[Analyser]")


#css
st.markdown("""
    <style>
        .stApp{
            background-image:url('https://images.unsplash.com/photo-1619252584172-a83a949b6efd?fm=jpg&q=60&w=3000&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8NHx8d2hpdGUlMjBncmFkaWVudHxlbnwwfHwwfHx8MA%3D%3D');
            background-size: cover;
            color: black;
            font-style: italic;
        }
        .Product{
            box-shadow: rgb(38, 57, 77) 0px 20px 30px -10px;
            background-color: black;
            color: white;
            padding:10px;
            border-radius: 10px;
            }
        img{
            border-radius: 20px;
            }
        b{
            color:gold;
        }
        i{ color: orange;}
    </style>
""", unsafe_allow_html=True)




#Python LLM
if 'db' not in st.session_state:
    st.session_state.db = [] #storing review objs




if 'p' not in st.session_state:
    st.session_state.p = {
        "Groceries" : {
            "ts" : 5.0,
            "c"  : 1,
            "icon" : "https://media.istockphoto.com/id/1542614865/photo/man-shopping-vegetables-in-groceries-store.jpg?s=612x612&w=0&k=20&c=e4cvmZDGoWJjzfzzAX4CMwU-xmxjUxJ1cRa5GUU3yFo=",
            "sales" : "₹30000",
            "offers" : "20% discount on baking",
            "report" : "usally busy in between 11:00 to 22:00"
        },
        "Clothing and Accessories" : {
            "ts" : 3.0,
            "c"  : 1,
            "icon" : "https://img.freepik.com/premium-photo/clothing-store-customer-holding-shirt_482257-84026.jpg",
            "sales" : "₹25000",
            "offers" : "40% discount on footwear",
            "report" : "usally busy in between 16:00 to 22:00"
        },
        "Electronics" : {
            "ts" : 4.0,
            "c"  : 1,
            "icon" : "https://media.gettyimages.com/id/507566164/photo/woman-buys-the-tv.jpg?s=612x612&w=gi&k=20&c=uXv7iJw6VJLepqIn_9dM7auQLPJI5qQIKUdXOmFhh-U=",
            "sales" : "₹180000",
            "offers" : "50% discount on gym and mobiles",
            "report" : "usally busy in between 18:00 to 22:00"
        }
    }
 


def analyse(txt):
    txt = txt.lower()
    p_words = ["happy", "worthful", "better", "good", "great", "high quality", "low price"]
    n_words = ["regret", "cheap", "bad", "worst", "ugly", "torn", "damaged", "low quality", "poor"]
    p = sum(txt.count(w) for w in p_words)
    n = sum(txt.count(w) for w in n_words)
    if p>n:
        return "Positive","#0A8F0A"
    elif n>p:
        return "Negative", "#DA003A"
    else:
        return "Neutral","#F38F02EE"


#Main UI - sidebar, Home, Analytics
select = st.sidebar.radio("Admin Dashbord", ["Main","Feedback", "Analytics"])


if select == "Main":
    menu = ["🏚️Home", "ℹ️About", "🛍️Shop", "🛒Cart"]
    page = st.tabs(menu)
    if page == "🏚️Home":
        st.text("This is Home page")
    elif page == "ℹ️About":
        st.text("This is About")
    elif page == "🛍️Shop":
        st.text("This is Shopping")
    elif page == "🛒Cart":
        st.text("This is Cartpage")
    c1, c2 = st.columns(2)
    with c1:
        st.text("Try out a limited version of Streamlit right in your browser. \nJust edit the code below and the app on the right updates automatically. For the real thing, install our Python library.")
        st.text("Try out a limited version of Streamlit right in your browser. \nJust edit the code below and the app on the right updates automatically. For the real thing, install our Python library.")
        if st.button("LAUNCH"):
            st.balloons()
    with c2:
        st.image("https://static.vecteezy.com/system/resources/thumbnails/057/068/323/small/single-fresh-red-strawberry-on-table-green-background-food-fruit-sweet-macro-juicy-plant-image-photo.jpg", width=400)




elif select == "Feedback":
    st.subheader("My categories")
    cols = st.columns(3)
    for i, (name, info) in enumerate(st.session_state.p.items()):
        with cols[i]:
            avg = round(info['ts']/info['c'])
            st.markdown(f'''
                <div class="Product">
                    <img src="{info['icon']}" />
                    <h3> {name} </h3>
                    <p> {"🌟" * int(avg)}
                    <div class="data">
                        <span> Total Sales - <big><b>{info['sales']}</b></big> </span> <br>
                        <span> offers - <i>{info['offers']}</i> </span> <br>
                        <span> traffic - <i>{info['report']}</i> </span>
                    </div>  
                </div>
            ''', unsafe_allow_html=True)
            with st.expander("📰Reviews"):
                pro_reviews = [r for r in st.session_state.db if r['prod'] == name]
                if pro_reviews:
                    for r in pro_reviews:
                        st.markdown(f'''
                                <div class="review_bar" style="border-color: "{r['color']};background-color: gray;>
                                    <small><b> {r['email']} </b>| {r['sent']} </small> <br/>
                                    <i> {r['txt']} </i>
                                </div>
                        ''', unsafe_allow_html=True)




    st.divider()
    st.subheader("|Feedback form")
    c1, c2 = st.columns(2)
    with c1:
        em = st.text_input("Enter email")
        sr = st.select_slider("input rating", options=[1,2,3,4,5], value=3)
        sp = st.selectbox("Select category,", ["--select--"]+list(st.session_state.p.keys()))




    with c2:
        tx = st.text_area("Write review: ")
        if st.button("Submit reviews", use_container_width=True):
            if not re.match(r"^[a-zA-Z0-9._%+]+@[a-zA-Z0-9._-]+\.[a-zA-Z]{2,}$", em):
                st.error("!Please ensure a proper mailId.")
            elif sp == "--select--":
                st.warning("Please Select a Category to review.")
            elif any(r for r in st.session_state.db if r['email']==em and r['prod'] == sp):
                st.warning(f'You have already submitted the review for this product')
            elif tx:
                sent, colr = analyse(tx)
                st.session_state.db.append({
                    "email":em,
                    "prod":sp,
                    "txt":tx,
                    "stars":sr,
                    "sent":sent,
                    "color":colr
                    })
               
                st.session_state.p[sp]['c'] +=1
                st.session_state.p[sp]['ts']+=sr
                st.success("Thank u for your feedback.")
                time.sleep(5)
                st.rerun()
 


elif select == "Analytics":
    st.subheader("Analytics")
    if not st.session_state.db:
        st.info("No Reviews are available right now.")
    else:
        df = pd.DataFrame(st.session_state.db)
        colA, colB = st.columns(2)


        with colA:
            st.write("_Sentiment Distribution")
            fig_pie = px.pie(df, names="sent", color="sent", color_discrete_map={'Positive😀': '#008000', 'Neutral😑' : "#2DA8FF", 'Negative🥲':"#EB1463"})
            st.plotly_chart(fig_pie, use_container_width=True)
        with colB:
            st.write("_Reviews per Product,")
            pro_counts = df['prod'].value_counts().reset_index()
            fig_bar = px.bar(pro_counts, x='prod', y='count', color='prod', title='Feedback Volume')
            st.plotly_chart(fig_bar, use_container_width=True)


        st.divider()
        st.write("My Feedbacks,")
        st.dataframe(df[['email', 'prod', 'stars', 'sent', 'txt']], use_container_width=True)






