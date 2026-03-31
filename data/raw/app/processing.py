import os
import pandas

os.chdir("data")
print(os.getcwd())

raw_path = os.path.join("raw", "app")

filenames = sorted([f for f in os.listdir(raw_path) if f.endswith(".txt")])


for filename in filenames:
    print(f"Processing {filename}...")
    df = pandas.read_csv(
        os.path.join(raw_path, filename),
        sep="\t",
        header=None,
    )

    # sometimes independents get added here, drop them
    df = df.iloc[:, :8]

    df.columns = [
        "STATE",
        "Total Votes",
        "Dem Votes",
        "Dem %",
        "Dem EV",
        "Rep Votes",
        "Rep %",
        "Rep EV",
    ]

    df = df.drop(columns=["Dem EV", "Rep EV"])

    # replace any instances of -- with 0
    df = df.replace("-- ", "0")

    # set column types
    # rstrip the whitespace from the state name
    df["STATE"] = df["STATE"].str.strip().str.replace("*", "")
    # print(df["STATE"].unique())
    df["Total Votes"] = df["Total Votes"].str.replace(",", "").astype(int)
    df["Dem Votes"] = df["Dem Votes"].str.replace(",", "").astype(int)
    df["Dem %"] = df["Dem %"].astype(str).str.replace("%", "").astype(float)
    df["Rep Votes"] = df["Rep Votes"].str.replace(",", "").astype(int)
    df["Rep %"] = df["Rep %"].astype(str).str.replace("%", "").astype(float)

    new_filename = os.path.join(
        "clean", "app", filename.split(".")[0] + "_processed.csv"
    )
    df.to_csv(new_filename, index=False)
    # os.remove(filename)
    # os.rename(filename, os.path.join("raw", filename))
