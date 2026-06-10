import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

df_raw = pd.read_csv('bls_unemployment_data1.csv', skiprows=11)

df_raw.columns = df_raw.columns.str.strip()

df_melted = df_raw.melt(id_vars=['Year'], 
                        value_vars=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
                        var_name='Month', 
                        value_name='Unemployment_Rate')


df_melted['Date'] = pd.to_datetime(df_melted['Year'].astype(str) + '-' + df_melted['Month'] + '-01', format='%Y-%b-%d')


df_melted = df_melted.sort_values('Date').reset_index(drop=True)


df_melted = df_melted.dropna(subset=['Unemployment_Rate'])

print("\n--- Cleaned Data Preview ---")
print(df_melted.head())


df_melted.to_csv('cleaned_unemployment_data.csv', index=False)


plt.plot(df_melted['Date'], df_melted['Unemployment_Rate'], color='blue', linewidth=2, label='Unemployment Rate')


plt.title('U.S. Unemployment Rate Over Time (2016 - 2026)', fontsize=14, fontweight='bold')
plt.ylabel('Rate (%)')
plt.xlabel('Year')
plt.legend()
plt.tight_layout()

plt.savefig('us_unemployment_rate_plot.png', dpi=300)
plt.close()

print("\n graph successfully saved as 'us_unemployment_rate_plot.png' ")
