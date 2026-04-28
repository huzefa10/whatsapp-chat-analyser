import matplotlib.pyplot as plt
from wordcloud import WordCloud
import pandas as pd
from collections import Counter
import emoji
from urlextract import URLExtract
extractor = URLExtract()


def fetch_stats(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['users'] == selected_user]

    # fetch no. of messages
    num_messages = df.shape[0]

    # fetch no. of words
    words = []
    for messg in df['messages']:
        words.extend(messg.split())
    num_words = len(words)

    # fetch no. of media messages
    num_media_message = df[df['messages']=='<Media omitted>\n'].shape[0]

    #fetch no. of links
    links = []
    for message in df['messages']:
        links.extend(extractor.find_urls(message))

    return num_messages, num_words, num_media_message, len(links)

def fetch_busy_users(df):
    # df['users'].replace(df['users'].value_counts().index.tolist(),
    #                     ['Moiz', 'Burhanuddin', 'Taher', 'Fakhruddin', 'Murtaza', 'Abdul Qadir', 'Abdul Qadir',
    #                      'Sir Huzefa', 'Husain', 'Husain Germany', 'Group_Notification'], inplace=True)
    x = df['users'].value_counts()
    df = round((df['users'].value_counts()/df.shape[0])*100, 2).reset_index().rename(columns={'users':'name', 'count':'percent'})

    return x, df

def create_wordcloud(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['users']==selected_user]

    f = open('stop_hinglish.txt', 'r')
    stop_words = f.read()

    # removed Media omitted
    temp = df[df['messages'] != '<Media omitted>\n']

    # removed group notification
    temp = temp[temp['users'] != 'group_notification']

    def remove_stop_words(message):
        y=[]
        for word in message.lower().split():
            if word not in stop_words:
                y.append(word)
        return " ".join(y)

    wc = WordCloud(width=500, height=500, min_font_size=10, background_color='white')
    temp['messages'] = temp['messages'].apply(remove_stop_words)
    df_wc = wc.generate(temp['messages'].str.cat(sep=" "))
    return df_wc

def most_common_words(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['users']==selected_user]

    # removed Media omitted
    temp = df[df['messages'] != '<Media omitted>\n']

    # removed group notification
    temp = temp[temp['users'] != 'group_notification']

    # remove stop_words
    f = open('stop_hinglish.txt', 'r')
    stop_words = f.read()
    words= []
    for message in temp['messages']:
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)

    most_common_df = pd.DataFrame(Counter(words).most_common(20))
    return most_common_df

# Emoji Analysis

def emoji_helper(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['users']==selected_user]

    emojis = []
    for message in df['messages']:
        emojis.extend(c for c in message if emoji.is_emoji(c))

    emoji_df = pd.DataFrame(Counter(emojis).most_common(20))
    emoji_df.rename(columns={0:'Emojis', 1:'Count'}, inplace = True)

    return emoji_df

# Monthly timeline

def monthly_timeline(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['users']==selected_user]

    timeline=df.groupby(['year','month_num','month']).count()['messages'].reset_index()

    time = []
    for i in range(timeline.shape[0]):
        time.append(timeline['month'][i] + " - " + str(timeline['year'][i]))

    timeline['time'] = time

    return timeline

# Daily timeline

def daily_timeline(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['users']==selected_user]

    daily_timeline_df=df.groupby('only_date').count()['messages'].reset_index()

    return daily_timeline_df

def week_activity_map(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['users']==selected_user]

    return df['day_name'].value_counts()

def monthly_activity_map(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['users']==selected_user]

    return df['month'].value_counts()