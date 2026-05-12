import matplotlib.pyplot as plt
import seaborn as sns


def profitable_chart(df_regional):
    df_regional['Label'] = df_regional['Region'] + " - " + df_regional['Sub-Category']
    df_regional['Margin%'] = (df_regional['Total_profit'] / df_regional['Total_sales']) * 100
    plt.figure(figsize=(10, 8))
    sns.set_style("whitegrid")
    
    colors = ["#2ecc71" if x > 0 else "#e74c3c" for x in df_regional["Margin%"]]
    sns.barplot(data= df_regional, x="Label", y ="Margin%", hue ="Label", palette = colors, legend=False)

    plt.xticks(rotation=45, ha='right')
    plt.title("Top Performers vs Bottom Performers in terms of Profitability", fontsize = 16)
    plt.axhline(0, color='black', linewidth=1)
    
    plt.tight_layout()
    plt.savefig("Top5comparision.png") 
    plt.close()
    
    return "Chart saved successfully!"

def customer_segmentation_chart(df_customer_segment):
    plt.figure(figsize = (10,6))
    sns.set_style("whitegrid")

    df_customer_segment = df_customer_segment.sort_values("Margin%", ascending=False)
    ax = sns.barplot(data = df_customer_segment, x = 'Ship Mode', y = 'Margin%', palette='magma', hue='Ship Mode', legend=False)

    plt.title("Profit Margin by Customer Segment", fontsize = 14)
    plt.ylabel("Margin(%)")
    plt.tight_layout()
    plt.savefig("customer_segments.png")
    plt.close()

    return "Customer segmentation chart saved successfully!"
