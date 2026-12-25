import streamlit as st
import pandas as pd
import preprocessor,helper
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.figure_factory as ff
import plotly.graph_objects as go
import numpy as np
from scipy.stats import gaussian_kde
df= pd.read_csv('athlete_events.csv')
region_df = pd.read_csv('noc_regions.csv')

df= preprocessor.preprocess(df,region_df)
st.sidebar.title("Olympics Analysis")
user_menu = st.sidebar.radio(
    'Select an option',
    ('Medal Tally','Overall Analysis','Country-wise Analysis','Athlete wise Analysis')
)

if user_menu == 'Medal Tally':
    st.header("Medal Tally")
    years,country= helper.country_year_list(df)

    selected_year = st.sidebar.selectbox("Select Year",years)
    selected_country = st.sidebar.selectbox("Select Country",country)
    medal_tally = helper.fetch_medal_tally(df,selected_year,selected_country)


    if selected_year=='Overall' and selected_country=='Overall':
        st.title("Overall Tally")
    if selected_year != 'Overall' and selected_country=='Overall':
        st.title(f" Medal Tally in {selected_year} Olympics")
    if selected_year!='Overall'and selected_country !='Overall':
        st.title(f"{selected_country} performance in {selected_year} Olympics")
    st.table(medal_tally) 

if user_menu=='Overall Analysis':
    editions= df['Year'].unique().shape[0]-1
    cities= df['City'].unique().shape[0]
    sports=df['Sport'].unique().shape[0]
    events= df['Event'].unique().shape[0]
    athletes= df['Name'].unique().shape[0]
    nations= df['region'].unique().shape[0]

    col1,col2,col3 = st.columns(3)
    with col1:
        st.header("Editions")
        st.title(editions)
    with col2:
        st.header("Hosts")
        st.title(cities)
    with col3:
        st.header("Sports")
        st.title(editions)

    col1,col2,col3 = st.columns(3)
    with col1:
        st.header("Events")
        st.title(events)
    with col2:
        st.header("Nations")
        st.title(nations)
    with col3:
        st.header("Athletes")
        st.title(athletes)

    nations_over_time=  helper.data_over_time(df,'region')
    fig= px.line(nations_over_time,x="Edition",y="region")
    st.title("Participating nations over the years")
    st.plotly_chart(fig) 

    events_over_time=  helper.data_over_time(df,'Event')
    fig= px.line(events_over_time,x="Edition",y="Event")
    st.title("Events over the years")
    st.plotly_chart(fig)  

    athletes_over_time=  helper.data_over_time(df,'Name')
    fig= px.line(athletes_over_time,x="Edition",y="Name")
    st.title("Athletes over the years")
    st.plotly_chart(fig) 

    st.title("No. of Events over time(Every Sport)")
    fig,ax= plt.subplots(figsize=(20,20))
    x= df.drop_duplicates(['Year','Sport','Event'])
    ax= sns.heatmap(x.pivot_table(index='Sport',columns='Year',values='Event',aggfunc='count').fillna(0),annot=True)
    st.pyplot(fig)
    Sports = helper.sport_list(df)

    st.title("Most successful Athletes")
    sport= st.sidebar.selectbox("Select Sports",Sports)
    x= helper.most_successful(df,sport)
    st.table(x)

if user_menu=='Country-wise Analysis':
    
     country= helper.country_list(df)
     count= st.sidebar.selectbox("Select Country",country)
     st.title(f"Year-wise medal_tally of {count}")
     country_df=helper.yearwise_medal_tally(df,count)
     fig = px.line(country_df, x="Year",y="Medal")
     st.plotly_chart(fig)

     st.title(count + " excels in the following sports")
     pt= helper.country_event_heatmap(df,count)
     fig,ax = plt.subplots(figsize=(25,25))
     ax = sns.heatmap(pt,annot=True)
     st.pyplot(fig)

     st.title(f"Most successful people of {count}")
     z= helper.most_successful_countrywise(df,count)
     st.table(z)


if user_menu == 'Athlete wise Analysis':

    athlete_df = df.drop_duplicates(subset=['Name', 'region'])

    # Age Distribution
    st.title("Distribution of Age")

    x1 = athlete_df['Age'].dropna()

    x2 = athlete_df[athlete_df['Medal'] == 'Gold']['Age'].dropna()

    x3 = athlete_df[athlete_df['Medal'] == 'Silver']['Age'].dropna()

    x4 = athlete_df[athlete_df['Medal'] == 'Bronze']['Age'].dropna()

    fig, ax = plt.subplots(figsize=(12, 6))

    sns.kdeplot(x=x1, label='Overall Age', ax=ax)

    sns.kdeplot(x=x2, label='Gold Medalist', ax=ax)

    sns.kdeplot(x=x3, label='Silver Medalist', ax=ax)

    sns.kdeplot(x=x4, label='Bronze Medalist', ax=ax)

    ax.set_title('Distribution of Age')
    ax.set_xlabel('Age')
    ax.set_ylabel('Density')
    ax.legend()

    st.pyplot(fig)


    # Age Distribution with respect to Sports
    st.title("Distribution of Age wrt Sports (Gold Medalists)")

    famous_sports = [
        'Basketball', 'Judo', 'Football', 'Tug-Of-War', 'Athletics',
        'Swimming', 'Badminton', 'Sailing', 'Gymnastics',
        'Art Competitions', 'Handball', 'Weightlifting', 'Wrestling',
        'Water Polo', 'Hockey', 'Rowing', 'Fencing',
        'Shooting', 'Boxing', 'Taekwondo', 'Cycling', 'Diving',
        'Canoeing', 'Tennis', 'Golf', 'Softball', 'Archery',
        'Volleyball', 'Synchronized Swimming', 'Table Tennis',
        'Baseball', 'Rhythmic Gymnastics', 'Rugby Sevens',
        'Beach Volleyball', 'Triathlon', 'Rugby', 'Polo', 'Ice Hockey'
    ]

    fig, ax = plt.subplots(figsize=(14, 7))

    for sport in famous_sports:

        temp_df = athlete_df[athlete_df['Sport'] == sport]

        gold_ages = temp_df[temp_df['Medal'] == 'Gold']['Age'].dropna()

        if len(gold_ages) > 1:

            sns.kdeplot(
                x=gold_ages,
                label=sport,
                ax=ax
            )

    ax.set_xlabel('Age')
    ax.set_ylabel('Density')

    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')

    st.pyplot(fig)


    # Height Vs Weight
    sport_list = df['Sport'].unique().tolist()

    sport_list.sort()

    sport_list.insert(0, 'Overall')

    st.title('Height Vs Weight')

    selected_sport = st.selectbox('Select a Sport', sport_list)

    temp_df = helper.weight_v_height(df, selected_sport)

    fig, ax = plt.subplots(figsize=(10, 6))

    sns.scatterplot(
        data=temp_df,
        x='Weight',
        y='Height',
        hue='Medal',
        style='Sex',
        s=60,
        ax=ax
    )

    st.pyplot(fig)


    # Men Vs Women Participation
    st.title("Men Vs Women Participation Over the Years")

    final = helper.men_vs_women(df)

    fig = px.line(
        final,
        x="Year",
        y=["Male", "Female"],
        title="Men Vs Women Participation Over the Years"
    )

    st.plotly_chart(fig)
