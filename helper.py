import numpy as np
def X(df):
    medal_tally = df.drop_duplicates(subset=['Team','NOC','Games','Year','City','Sport','Event','Medal'])
    medal_tally= medal_tally.groupby('region').sum()[['Gold','Silver','Bronze']].sort_values('Gold', ascending=False).reset_index()
    medal_tally['total']= medal_tally['Gold'] + medal_tally['Silver'] + medal_tally['Bronze']

    medal_tally['Gold']= medal_tally['Gold'].astype('int')
    medal_tally['Silver']= medal_tally['Silver'].astype('int')
    medal_tally['Bronze']= medal_tally['Bronze'].astype('int')
    medal_tally['total']= medal_tally['total'].astype('int')
    return medal_tally

def country_year_list(df):
    years= df['Year'].unique().tolist()
    years.sort()
    years.insert(0,'Overall')
    country = df['region'].dropna().unique().tolist()
    country.sort()
    country.insert(0,'Overall')

    return years,country

def sport_list(df):
    sport = df['Sport'].unique().tolist()
    sport.insert(0,'Overall')
    return sport
def fetch_medal_tally(df,year,country):
    medal_df= df.drop_duplicates(subset=['Team','NOC','Games','Year','City','Sport','Event','Medal'])
    flag=0
    if year == 'Overall' and country=='Overall':
        temp_df= medal_df
    if year == 'Overall' and country!='Overall':
         flag=1
         temp_df = medal_df[medal_df['region']==country]
    if year != 'Overall' and country == 'Overall':
        temp_df= medal_df[medal_df['Year']==year]
    if year != 'Overall' and country !='Overall':
        temp_df= medal_df[(medal_df['Year']==year) & (medal_df['region']==country)]
    if flag==1:
            X= temp_df.groupby('Year').sum()[['Gold','Silver','Bronze']].sort_values('Year').reset_index()
    else:
            X= temp_df.groupby('region').sum()[['Gold','Silver','Bronze']].sort_values('Gold',ascending=False).reset_index()



    X['total']= X['Gold'] + X['Silver'] + X['Bronze']
    X['Gold']= X['Gold'].astype('int')
    X['Silver']= X['Silver'].astype('int')
    X['Bronze']= X['Bronze'].astype('int')
    X['total']= X['total'].astype('int')
    return X


def data_over_time(df,col):
     data_over_time= df.drop_duplicates(['Year',col])['Year'].value_counts().reset_index().sort_values('Year')
     data_over_time.rename(columns={'Year':'Edition','count':col},inplace=True)
     return data_over_time

def most_successful(df, sport):

    temp_df = df.dropna(subset=['Medal'])

    if sport != 'Overall':
        temp_df = temp_df[temp_df['Sport'] == sport]

    medals = temp_df['Name'].value_counts().head(15)

    medals = medals.rename_axis('Name').reset_index(name='Medal_Count')

    result = medals.merge(
        df[['Name', 'Sport', 'region']].drop_duplicates(subset='Name'),
        on='Name',
        how='left'
    )

    return result
def country_list(df):
     country= df['region'].dropna().unique().tolist()
     return country

def yearwise_medal_tally(df,country):
     temp_df= df.dropna(subset=['Medal'])
     temp_df.drop_duplicates(subset=['Team','NOC','Games','City','Sport','Event','Medal'],inplace=True)
     new_df= temp_df[temp_df['region']==country]
     final_df = new_df.groupby('Year').count()['Medal'].reset_index()
     return final_df

def country_event_heatmap(df,country):
     temp_df= df.dropna(subset=['Medal'])
     temp_df.drop_duplicates(subset=['Team','NOC','Games','Year','City','Sport','Event','Medal'],inplace=True)
     new_df = temp_df[temp_df['region']==country]
     pt= new_df.pivot_table(index='Sport',columns='Year',values='Medal',aggfunc='count').fillna(0)
     return pt

def most_successful_countrywise(df,country):

    temp_df = df.dropna(subset=['Medal'])

    
    temp_df = temp_df[temp_df['region'] == country]

    medals = temp_df['Name'].value_counts().head(15)

    medals = medals.rename_axis('Name').reset_index(name='Medal_Count')

    result = medals.merge(
        df[['Name', 'Sport', 'region']].drop_duplicates(subset='Name'),
        on='Name',
        how='left'
    )

    return result


def weight_v_height(df, sport):

    athlete_df = df.drop_duplicates(
        subset=['Name', 'region']
    ).copy()

    athlete_df['Medal'] = athlete_df['Medal'].fillna('No Medal')

    if sport != 'Overall':

        temp_df = athlete_df[athlete_df['Sport'] == sport]

        return temp_df

    else:

        return athlete_df


def men_vs_women(df):

    athlete_df = df.drop_duplicates(
        subset=['Name', 'region', 'Year']
    )

    men = athlete_df[athlete_df['Sex'] == 'M'].groupby('Year').size().reset_index(name='Male')

    women = athlete_df[athlete_df['Sex'] == 'F'].groupby('Year').size().reset_index(name='Female')

    final = men.merge(women, on='Year', how='outer')

    final.fillna(0, inplace=True)

    final = final.sort_values('Year')

    return final
              
     
