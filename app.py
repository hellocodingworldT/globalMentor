import streamlit as st
import google.generativeai as genai
import requests


api_key_ai = st.secrets["API_KEY_AI"]
genai.configure(api_key=api_key_ai)
CONFIRM_KEY= st.secrets["API_KEY_DATA"]

model = genai.GenerativeModel('gemini-3.5-flash')


st.set_page_config(
    page_title="AI 글로벌 지식 멘토",
    page_icon="🌍",
    layout="wide"
)

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.stApp{
    background: linear-gradient(180deg,#EAF6FF,#F9FCFF);
}

/* 위쪽 여백 */
.block-container{
    max-width:1100px;
    padding-top:2rem;
}

/* 버튼 */
.stButton>button{
    background:#2F80ED;
    color:white;
    border:none;
    border-radius:15px;
    padding:14px 30px;
    font-size:22px;
    font-weight:bold;
    width:320px;
    transition:0.3s;
}

.stButton>button:hover{
    background:#1565C0;
    transform:scale(1.03);
}

/* 배지 */
.badge{
    display:inline-block;
    background:#D6ECFF;
    color:#1565C0;
    padding:8px 18px;
    border-radius:30px;
    font-weight:bold;
    font-size:17px;
}

/* 제목 */

.title{
    font-size:55px;
    font-weight:800;
    color:#1565C0;
    margin-top:15px;
}

.subtitle{
    font-size:24px;
    color:#444;
    line-height:1.8;
}

/* 카드 */

.card{
    background:white;
    border-radius:25px;
    padding:30px;
    text-align:center;
    box-shadow:0px 10px 25px rgba(0,0,0,0.08);
    height:300px;
}

.card-title{
    font-size:24px;
    font-weight:bold;
    margin-top:10px;
}

.card-text{
    color:#666;
}

/* 파란 박스 */

.info{
    background:#E9F5FF;
    border-radius:20px;
    padding:25px;
    margin-top:30px;
}

/* 타임라인 */

.step{
    text-align:center;
    font-size:22px;
    font-weight:bold;
}

.footer{
    color:gray;
    text-align:center;
    margin-top:60px;
}

</style>
""", unsafe_allow_html=True)


if "page" not in st.session_state:
    st.session_state.page=0

if st.session_state.page==0:
    st.markdown(
        """
        <br>
        <div class='badge'>🏛️ 외교부 공공데이터 활용 AI 교육 서비스</div>""",
        unsafe_allow_html=True
    )
    st.markdown("""
        <div class='title'>
        🌍 AI와 함께 떠나는 세계 탐험
        </div>
        """,unsafe_allow_html=True)


    left,right=st.columns([1.3,1])
    with left:
  
        st.markdown("""
        <div class='subtitle'>
        외교부 공공데이터를 기반으로<br>
        AI와 대화하며 세계 여러 나라를 재미있게 배워보세요.
        <br><br>
        ✔ 수행평가 준비<br>
        ✔ 국가 탐구 활동<br>
        ✔ 여행 정보 학습<br>
        ✔ 한국과의 관계 이해
        </div>
        """,unsafe_allow_html=True)
    with right:
        st.write("###")
        st.write("###")
        st.image(
            "https://i.pinimg.com/1200x/8a/21/2d/8a212d7fbea909a4898bcb678d8f890e.jpg",
            width='stretch'
        )

    st.write("")
    # ---------------- 특징 ---------------- #

    st.markdown("## ✨ 서비스 특징")

   
    c1,c2,c3,c4=st.columns(4)
    with c1:
        st.markdown("""
        <div class='card'>
        <h1>🏛️</h1>
        <div class='card-title'>공식 데이터</div>
        <div class='card-text'>
        외교부 공공데이터를 활용하여
        신뢰할 수 있는 정보를 제공합니다.
        </div>
        </div>
        """,unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class='card'>
        <h1>🤖</h1>
        <div class='card-title'>AI 설명</div>
        <div class='card-text'>
        어려운 내용을
        쉽고 재미있게 설명합니다.
        </div>
        </div>
        """,unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class='card'>
        <h1>🎓</h1>
        <div class='card-title'>학년별 맞춤</div>
        <div class='card-text'>
        초등학생부터
        고등학생까지
        수준별 학습이 가능합니다.
        </div>
        </div>
        """,unsafe_allow_html=True)

    with c4:
        st.markdown("""
        <div class='card'>
        <h1>📝</h1>
        <div class='card-title'>수행평가</div>
        <div class='card-text'>
        보고서 작성과
        국가 탐구 활동을
        도와드립니다.
        </div>
        </div>
        """,unsafe_allow_html=True)

    # ---------------- 데이터 활용 ---------------- #

    st.markdown("""
    <div class='info'>

    # 💡 외교부 공공데이터를 이렇게 활용합니다.
    ✅ 국가 기본 정보
    ✅ 우리나라와의 무역 관계
    ✅ 여행 안전 정보
    ✅ 국가별 특징
    ✅ AI가 학생 눈높이에 맞게 설명

    </div>
    """,unsafe_allow_html=True)
    st.write("")


    # ---------------- 버튼 ---------------- #

    col1,col2,col3=st.columns([1,2,1])
    with col2:
        if st.button("🚀 세계 탐험 시작하기",width="content"):
            st.session_state.page=1
            st.rerun()

    st.markdown("""
    <div class='footer'>
    <hr>
    🌍 AI 글로벌 지식 멘토<br>
    Powered by 외교부 공공데이터 + Google Gemini AI
    </div>
    """,unsafe_allow_html=True)


########################################################################

elif st.session_state.page == 1:

    st.title("📝 사용자 정보 입력")
    st.write("AI가 맞춤형으로 설명하기 위해 정보를 입력해주세요.")

    st.write("")

    name = st.text_input( "🙋 이름",value=st.session_state.get("user_name", "")  )

    # 인기 국가 50개
    country_list = [
        "미국", "일본", "중국", "영국", "프랑스",
        "독일", "이탈리아", "스페인", "캐나다", "호주",
        "뉴질랜드", "러시아", "우크라이나", "인도", "인도네시아",
        "베트남", "태국", "필리핀", "말레이시아", "싱가포르",
        "몽골", "대만", "홍콩", "북한", "멕시코",
        "브라질", "아르헨티나", "칠레", "페루", "콜롬비아",
        "남아프리카공화국", "이집트", "케냐", "모로코", "나이지리아",
        "튀르키예", "사우디아라비아", "아랍에미리트", "카타르", "이스라엘",
        "이란", "그리스", "스위스", "네덜란드", "벨기에",
        "스웨덴", "노르웨이", "덴마크", "핀란드", "방글라데시"
    ]

    country = st.selectbox(
        "🌍 궁금한 나라를 선택하세요",
        country_list,
        index=None,
        placeholder="나라를 선택하세요."
    )

    level = st.selectbox(
        "🎓 학생 구분",
        ["초등학생", "중학생", "고등학생", "성인"],
        index=1
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅ 홈으로"):
            st.session_state.page = 0
            st.rerun()

    with col2:
        if st.button("🤖 AI와 대화 시작"):

            if name == "" or country == "":
                st.warning("이름과 나라를 입력해주세요.")
            else:
                st.session_state.user_name = name
                st.session_state.country = country
                st.session_state.user_level = level

                # 새로운 나라를 선택하면 이전 대화 삭제
                if "history" in st.session_state:
                    del st.session_state.history
                if "chat" in st.session_state:
                    del st.session_state.chat

                if "country_data" in st.session_state:
                    del st.session_state.country_data

                if "country_name" in st.session_state:
                    del st.session_state.country_name

                st.session_state.page = 2
                st.rerun()

########################################################################

elif st.session_state.page==2:
    

    name = st.session_state.get("user_name", "사용자")
    level = st.session_state.get("user_level", "중학생")
    search = st.session_state.get("country", "대한민국")


    SERVICE_KEY = CONFIRM_KEY
    URL_1 = "https://apis.data.go.kr/1262000/AccidentService/getAccidentList"
    params_1 = {
            "serviceKey": SERVICE_KEY,
            "numOfRows": 10,
            "pageNo": 1,
            "countryName": search

        }

    URL_2="https://apis.data.go.kr/1262000/CountryKorTradeService2/getCountryKorTradeList2"
    params_2={
            "serviceKey": SERVICE_KEY,
            "numOfRows": 10,
            "pageNo": 1,
            "cond[country_nm::EQ]": search

    }
    # 외교부_국가별 기본정보
    
    #외교부_국가·지역별 경제현황
    URL_3= "https://apis.data.go.kr/1262000/OverviewEconomicService/OverviewEconomicList"
    params_3={
        "serviceKey": SERVICE_KEY,
        "numOfRows": 10,
        "pageNo": 1,
        "cond[country_nm::EQ]": search
    }
    #외교부_국가·지역별 정치현항
    URL_4= "https://apis.data.go.kr/1262000/OverviewPoliticService/getOverviewPoliticList"
    params_4={
        "serviceKey": SERVICE_KEY,
        "numOfRows": 10,
        "pageNo": 1,
        "cond[country_nm::EQ]": search
    }
    #외교부_국가·지역별 일반사항
    URL_5= "https://apis.data.go.kr/1262000/OverviewGnrlInfoService//getOverviewGnrlInfoList"
    params_5={
        "serviceKey": SERVICE_KEY,
        "numOfRows": 10,
        "pageNo": 1,
        "cond[country_nm::EQ]": search
    }
    URL_6 = "https://apis.data.go.kr/1262000/CountryBasicService/getCountryBasicList"
    #외교부_국가별 기본정보
    params_6 = {
            "serviceKey": SERVICE_KEY,
            "numOfRows": 10,
            "pageNo": 1,
            "countryName": search

        }
    #외교부_국가·지역별 우리나라와의 관계
    URL_7 = " https://apis.data.go.kr/1262000/CountryBasicService/getCountryBasicList"

    #외교부_국가별 기본정보
    params_7={
        "serviceKey": SERVICE_KEY,
        "numOfRows": 10,
        "pageNo": 1,
        "cond[country_nm::EQ]": search
    }
    # response1 = requests.get(URL_1, params=params_1).text
    # response2 = requests.get(URL_2, params=params_2).text
    # response3 = requests.get(URL_3, params=params_3).text
    # response4 = requests.get(URL_4, params=params_4).text
    # response5 = requests.get(URL_4, params=params_5).text
    # response6 = requests.get(URL_4, params=params_6).text
    # response7 = requests.get(URL_4, params=params_7).text
    if (    "country_data" not in st.session_state
    or st.session_state.get("country_name") != search):

        response1 = requests.get(URL_1, params=params_1).text
        response2 = requests.get(URL_2, params=params_2).text
        response3 = requests.get(URL_3, params=params_3).text
        response4 = requests.get(URL_4, params=params_4).text
        response5 = requests.get(URL_5, params=params_5).text
        response6 = requests.get(URL_6, params=params_6).text
        response7 = requests.get(URL_7, params=params_7).text

        st.session_state.country_data = f"""
                                        사건사고 예방정보 :
                                        {response1}

                                        우리나라와의 무역관계 :
                                        {response2}

                                        경제현황 :
                                        {response3}

                                        정치현황 :
                                        {response4}

                                        일반사항 :
                                        {response5}

                                        국가 기본정보 :
                                        {response6}

                                        우리나라와의 관계 :
                                        {response7}
                                        """

    st.session_state.country_name = search
    if "history" not in st.session_state:
        st.session_state.history=[{"role":"user",
                                "parts":[{"text":
                                            f"""나라에 대한 외교부에서 가져온 사전 정보를 보내줄게
                                            {st.session_state.country_data}
                                            
                                            사용자의 이름은 {name}이다.

                                            사용자는 {level}이다.

                                            답변은 반드시 {level}의 눈높이에 맞게 설명한다.

                                            어려운 용어는 쉽게 풀어서 설명하고,
                                            예시를 많이 들어 이해하기 쉽게 설명한다.

                                            질문한 나라에 대해 외교부 데이터를 바탕으로 정확하게 설명한다.
                                            
                                            대화를 주고 받으면서 사용자가 잘 기억하고 이해할 수 있도록 대화를 유도한다

                                            사용자의 이름을 가끔 불러주면서 친근하게 대화한다.
                                            퀴즈를 낼 때 글자수 힌트를 틀리지말자
                                            퀴즈 낼때는 꼭 알려준것만 내자
                                            }}"""}]}]
    if "chat" not in st.session_state:
        st.session_state.chat = model.start_chat(
            history=st.session_state.history
        )

    for message in st.session_state.history[1:]:
        if message["role"] == "user":
            with st.chat_message("user"):
                st.markdown(message["parts"][0]["text"])
        else:
            with st.chat_message("assitant"):
                st.markdown(message["parts"][0]["text"])

    user_input=st.chat_input(f'{search} 대하여 궁금한 내용을 입력하세요 (기본정보, 정치, 경제, 치안, 우리나라와 관계 등)')
    if user_input:
        with st.chat_message("user"):
            st.markdown(user_input)
        with st.chat_message("assistant"):  
            with st.spinner("🌍 AI가 답변을 준비하고 있습니다..."):
                response = st.session_state.chat.send_message(user_input)
            st.markdown(response.text)
        st.session_state.history.append({"role":"user","parts":[{"text":user_input}]})
        st.session_state.history.append({"role":"model","parts":[{"text":response.text}]})