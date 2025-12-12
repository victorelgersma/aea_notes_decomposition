import matplotlib.pyplot as plt
import pandas as pd

primary_label="Primary Energy Used (PJ)"
secondary_label="Electricity Generation (PJe)"

data = {
        primary_label: [100,80],
        secondary_label: [40,80]
}

df= pd.DataFrame(data)

df["Intensity"] = df[primary_label] / df[secondary_label]

fig, ax = plt.subplots()    # Create a figure containing a single Axes.
ax.plot(df[primary_label], label=primary_label) # Plot some data on the Axes.
ax.plot(df[secondary_label], label=secondary_label) # Plot some data on the Axes.
ax.legend()
plt.xlabel("Year")
plt.ylabel("TWh")
plt.savefig('stuff.webp')                  # Show the figure.

with open("table.md", "w") as f:
    f.write(df.to_markdown(index=False))

V = 60
I = (2.5+1)/2
delta_V = (80-40)
delta_I =1-2.5
Intensity_effect = (delta_I * V)
Volume_effect= (delta_V * I)
delta_E=  Intensity_effect + Volume_effect

values = {
        "V":V,
        "I":I,
        "delta_V":delta_V,
        "delta_I":delta_I,
        "Intensity_effect":Intensity_effect,
        "Volume_effect":Volume_effect,
        "delta_E": delta_E
}

df2=pd.DataFrame.from_dict(values,orient="index", columns=["value"])  

with open("table2.md", "w") as f:
    f.write(df2.to_markdown(index=True))

# Create stacked bar chart showing Intensity_effect, Volume_effect, and delta_E
import matplotlib.pyplot as plt

Intensity_effect = -90
Volume_effect = 70
delta_E = Intensity_effect + Volume_effect  # -20



