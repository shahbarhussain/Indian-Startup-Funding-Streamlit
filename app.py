import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(layout='wide', page_title='StartUp Analysis')

df = pd.read_csv('clean_startup_india.csv')
StartupList = sorted(df['startup'].unique().tolist())
investorlist = sorted(set(df['investor'].str.split(',').sum()))

def overall_analysis():
    col1,col2 = st.columns(2)
    # MoM Analysis
    with col1:
        st.subheader('MoM Analysis')
        selected_option = st.selectbox('Select type',['Amount','count'])

        if selected_option == 'Amount':
            temp = df.groupby(['year','month'])['amount'].sum().reset_index()
        else:
            temp = df.groupby(['year','month'])['amount'].count().reset_index()

        temp['x-axis']= temp['year'].astype(str) + '-' + temp['month'].astype(str)
        fig1, ax1 = plt.subplots()
        ax1.plot(temp['x-axis'], temp['amount'])
        n = 3
        ax1.set_xticks(range(0, len(temp['x-axis']), n))
        ax1.set_xticklabels(temp['x-axis'][::n], rotation=45, ha='right')
        st.pyplot(fig1)
    with col2:
        #Sector Analysis pie
        st.space(size='small')
        st.subheader('Sector Investments:')
        selected_option2 = st.selectbox('Select type',['Sum','count'])
        if selected_option2 == 'Sum':
            top20 =  df.groupby('vertical')['amount'].sum().sort_values(ascending=False).head(20)
            fig2, ax2 = plt.subplots()
            ax2.pie(top20,labels=top20.index, autopct="%0.1f%%")
            st.pyplot(fig2)
        else:
            top20 =  df.groupby('vertical')['amount'].count().sort_values(ascending=False).head(20)
            fig2, ax2 = plt.subplots()
            ax2.pie(top20,labels=top20.index, autopct="%0.1f%%")
            st.pyplot(fig2)

    #Metric Cards
    col3, col4,col5, col6 = st.columns(4)
    with col3:
        total_inv = round(df['amount'].sum())
        st.metric('Total investment',str(total_inv)+ ' Cr')
    with col4:
        max = round(df['amount'].max())
        st.metric('Max investment',str(max)+ ' Cr')
    with col5:
        avg = round(df.groupby('startup')['amount'].sum().mean())
        st.metric('Average investment',str(avg)+ ' Cr')
    with col6:
        total_startup_funded = len(set(df['startup'].unique()))
        st.metric('Total startup funded',total_startup_funded)

    # types of funding and City based
    with col1:
        st.subheader('Types of Funding')
        type_rounds = df['rounds'].value_counts().head(15)
        st.dataframe(type_rounds)
    with col2:
        st.subheader('City based Funding')
        type_city = df['city'].value_counts().head(15)
        st.dataframe(type_city)

        
    
def investor_details(inv):
    # recent 5 investments
    st.header(inv)
    last5_df = df[df['investor'].str.contains(inv)].head(5)[['date','startup','vertical','city','rounds','amount']]
    st.subheader('Most Recent Investments')
    st.dataframe(last5_df)

    # biggest investment and Sector based inv
    col1, col2 = st.columns(2)
    with col1:
        biggest_inv = df[df['investor'].str.contains(inv)].groupby('startup')['amount'].sum().sort_values(ascending=False).head(3)
        st.subheader('Biggest investments:')
        fig, ax = plt.subplots()
        ax.bar(biggest_inv.index, biggest_inv.values)
        st.pyplot(fig)
    with col2:
        sector_inv = df[df['investor'].str.contains(inv)].groupby('vertical')['amount'].sum()
        st.subheader('Sector Investments:')
        fig2, ax2 = plt.subplots()
        ax2.pie(sector_inv,labels=sector_inv.index, autopct="%0.1f%%")
        st.pyplot(fig2)

    # Stage based inv and city based inv
    with col1:
        rounds_inv = df[df['investor'].str.contains('inv')].groupby('rounds')['amount'].sum()
        st.subheader('Stage Investments:')
        fig3, ax3 = plt.subplots()
        ax3.pie(rounds_inv,labels=rounds_inv.index, autopct="%0.1f%%")
        st.pyplot(fig3)
    with col2:
        city_inv = df[df['investor'].str.contains('inv')].groupby('city')['amount'].sum()
        st.subheader('City Investments:')
        fig4, ax4 = plt.subplots()
        ax4.pie(city_inv,labels=city_inv.index, autopct="%0.1f%%")
        st.pyplot(fig4)

    # Year on Year inv
    with col1:
        year_inv = df[df['investor'].str.contains('inv')].groupby('year')['amount'].sum()
        st.subheader('YoY Investments:')
        fig5, ax5 = plt.subplots()
        ax5.plot(year_inv.index,year_inv.values)
        st.pyplot(fig5)

def startup_analysis(startup):
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.header(startup)
    with col1:
        value = df.loc[df['startup'].str.contains(startup),'vertical'].iloc[0]
        st.subheader(value)
    with col1:
        value = df.loc[df['startup'].str.contains(startup),'city'].iloc[0]
        st.subheader(value)
    with col2:
        #graph showing how much this company raised
        pass


option = st.sidebar.selectbox('Select Your option',['Overall Analysis','StartUp','Investor'])

if option=='Overall Analysis':
    st.title('Overall Analysis')
    overall_analysis()

elif option=='StartUp':
    st.title('StartUp Analysis')
    selected_startup = st.sidebar.selectbox('Select StartUp',StartupList)
    btn1 = st.sidebar.button('Find StartUp Details')
    if btn1:
        startup_analysis(selected_startup)

elif option=='Investor':
    st.title('Investor Analysis')
    selected_investor = st.sidebar.selectbox('Select Investor', investorlist)
    btn2 = st.sidebar.button('Find Investor Details')
    if btn2:
        investor_details(selected_investor)