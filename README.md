                            #NBA MVP Tracker
## Description
This project covers the MVP race for the top 4 NBA players who are in contention for the award, Nikola Jokic over the course of 11 seasons, Shai Gilgeous Alexander over the course of 8 seasons, Luka Doncic over the course of 7 seasons and Victor Wembanyama over the course of 3 seasons. Although the players don't all have the same amount of seasons played we are solely looking at their averages per game to make it more fair. 

## Tech Stack
- Python
- nba_api
- pandas
- matplotlib

## How to Run
1. Clone the Repository 
`git clone https://github.com/Slav-voz/nba-mvp-analytics.git`
2. Create a virtual environment
`python3 -m venv venv`
3. Activate it 
`source venv/bin/activate`
4. Install dependencies
`pip install nba_api pandas matplotlib seaborn jupyter`
5. Run the script 
`python3 src/fetch_players.py`

## Key Findings
- Luka Doncic and Nikola Jokic are leaders in the Assist sector with Luka Doncic leading at 8.1 Assists per Game and Nikola Jokic at 7.6 Assists Per Game
- Victor Wembanyama is the leader in Blocks by almost 4 times then the other 3 players, he averages 3.5 Blocks Per Game
- Luka Doncic is the leader in Points with a total of 29.0 Points Per Game
- Nikola Jokic and Victor Wembanyama are the leaders in Rebounding with Nikola Jokic averaging 11.1 Rebounds Per Game and Victor Wembanyama averaging 11 Rebounds Per Game
- Luka Doncic and Shai Gilgeous-Alexander tie for leader in Steals Per Game at 1.4 
- Based on the results Luka Doncic is the MVP over the course of his career compared to the rest of the players\

## Visualizations
![Points Per Game](visuals/points_per_game.png)
![Rebounds Per Game](visuals/rebounds_per_game.png)
![Assists Per Game](visuals/assists_per_game.png)
![Steals Per Game](visuals/steals_per_game.png)
![Blocks Per Game](visuals/blocks_per_game.png)