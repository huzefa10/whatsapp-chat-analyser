import streamlit as st
from matplotlib import pyplot as plt
import matplotlib as mpl

mpl.rcParams['font.family'] ='Segoe UI Emoji'


import preprocessor, helper

st.sidebar.title('Whatsapp chat analyzer')

uploaded_file = st.sidebar.file_uploader('Choose a file')
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data= bytes_data.decode('utf-8')
    # st.text(data)
    df = preprocessor.preprocess(data)

    # st.dataframe(df)

    # fetch unique users
    user_list = df['users'].unique().tolist()
    user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0, 'Overall')

    selected_user = st.sidebar.selectbox('Show analysis wrt',user_list)

    if st.sidebar.button("Show Analysis"):

        num_messages, words, num_media_message, links = helper.fetch_stats(selected_user, df)

        st.title('Whatsapp Chat Stats')
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.header("Total messages")
            st.title(num_messages)

        with col2:
            st.header("Total words")
            st.title(words)

        with col3:
            st.header("Total shared")
            st.title(num_media_message)

        with col4:
            st.header("Total links")
            st.title(links)

        # finding the busiest user int the grp
        if selected_user=='Overall':
            st.title('Most Busy Users')
            x, new_df = helper.fetch_busy_users(df)
            fig , ax = plt.subplots()

            col1, col2 = st.columns(2)

            with col1:
                ax.bar(x.index, x.values, color='red')
                plt.xticks(rotation='vertical')
                st.pyplot(fig)

            with col2:
                st.dataframe(new_df)
        # monthly timeline
        st.title('Monthly Timeline')
        timeline = helper.monthly_timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(timeline['time'], timeline['messages'], color = 'green')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        # daily timeline
        st.title('Daily Timeline')
        daily_timeline_df = helper.daily_timeline(selected_user, df)
        plt.figure(figsize=(18,10))
        fig, ax = plt.subplots()
        ax.plot(daily_timeline_df['only_date'], daily_timeline_df['messages'], color='green')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        #Activity Map
        st.title('Activity Map')
        col1, col2 = st.columns(2)
        with col1:
            st.header('Most busy day')
            busy_day = helper.week_activity_map(selected_user, df)
            fig, ax = plt.subplots()
            ax.bar(busy_day.index, busy_day.values)
            plt.xticks(rotation='vertical')
            st.pyplot(fig)
        with col2:
            st.header('Most busy month')
            busy_month = helper.monthly_activity_map(selected_user, df)
            fig, ax = plt.subplots()
            ax.bar(busy_month.index, busy_month.values, color='orange')
            plt.xticks(rotation='vertical')
            st.pyplot(fig)


        # Word cloud
        df_wc = helper.create_wordcloud(selected_user, df)
        fig, ax = plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)

        # Most common words
        most_common_df = helper.most_common_words(selected_user, df)
        fig, ax = plt.subplots()
        ax.barh(most_common_df[0],most_common_df[1])
        plt.xticks(rotation='vertical')
        st.title('Most common words')
        st.pyplot(fig)

        # Emoji Analysis
        emoji_df = helper.emoji_helper(selected_user, df)
        st.title("Emoji Analysis")
        col1, col2 = st.columns(2)

        with col1:
            st.dataframe(emoji_df)

        with col2:
            fig, ax = plt.subplots()
            ax.pie(emoji_df['Count'],labels= emoji_df['Emojis'], labeldistance = 1.2)
            st.pyplot(fig)
