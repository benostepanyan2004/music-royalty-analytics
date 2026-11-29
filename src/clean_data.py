import pandas as pd


# Reference tables
releases = pd.read_csv("data/reference/releases.csv", dtype={"upc": str})
platforms = pd.read_csv("data/reference/platforms.csv")


def fill_isrc(df):
    # Fill empty isrc from the release list, matched by artist + track
    df = df.merge(
        releases[["artist", "track", "isrc"]],
        on=["artist", "track"],
        how="left",
        suffixes=("", "_ref"),
    )
    df["isrc"] = df["isrc"].fillna(df["isrc_ref"])
    return df.drop(columns="isrc_ref")


# ---------- YouTube ----------

youtube = pd.read_csv(
    "data/interim/youtube.csv",
    parse_dates=["report_month"],
    dtype={"upc": str},
)
youtube_rows = len(youtube)
youtube_revenue = youtube["revenue"].sum()

youtube = fill_isrc(youtube)

# Deleted videos have a non-standard link (watch?v=deleted-...)
is_deleted = youtube["video_url"].str.contains("watch?v=deleted", regex=False)
youtube.loc[is_deleted, "video_url"] = "deleted"

youtube.to_csv("data/processed/youtube.csv", index=False)

# Read the saved file back and check it
check = pd.read_csv("data/processed/youtube.csv")
assert check["isrc"].notna().all(), "YouTube: empty isrc left"
assert len(check) == youtube_rows, "YouTube: row count changed"
assert round(check["revenue"].sum(), 2) == round(youtube_revenue, 2), "YouTube: revenue changed"

print("YouTube")
print("  Rows:", len(check))
print("  Revenue:", round(check["revenue"].sum(), 2))
print("  Deleted videos:", is_deleted.sum())


# ---------- DSP ----------

# Only empty cells are missing values
dsp = pd.read_csv(
    "data/interim/dsp.csv",
    parse_dates=["report_month"],
    dtype={"upc": str},
    keep_default_na=False,
    na_values=[""],
)
zero_rows = (dsp["revenue"] == 0).sum()
dsp_rows = len(dsp) - zero_rows
dsp_revenue = dsp["revenue"].sum()

dsp = fill_isrc(dsp)

# One artist credit per track: artist from the release list by isrc
unknown_isrc = set(dsp["isrc"]) - set(releases["isrc"])
assert not unknown_isrc, f"isrc not in releases.csv: {sorted(unknown_isrc)}"
dsp["artist"] = dsp["isrc"].map(dict(zip(releases["isrc"], releases["artist"])))

dsp["country"] = dsp["country"].fillna("Unknown")

# Platform name in the reports -> partner name from the platform list
new_names = set(dsp["platform"]) - set(platforms["report_name"])
assert not new_names, f"New platform names, add them to platforms.csv: {sorted(new_names)}"
dsp["platform"] = dsp["platform"].map(dict(zip(platforms["report_name"], platforms["platform"])))

dsp = dsp[dsp["revenue"] != 0]

dsp.to_csv("data/processed/dsp.csv", index=False)

# Read the saved file back and check it
check = pd.read_csv("data/processed/dsp.csv", keep_default_na=False, na_values=[""])
assert check.notna().all().all(), "DSP: empty values left"
assert len(check) == dsp_rows, "DSP: row count changed"
assert round(check["revenue"].sum(), 2) == round(dsp_revenue, 2), "DSP: revenue changed"

print("DSP")
print("  Rows:", len(check), f"({zero_rows} zero-revenue rows dropped)")
print("  Revenue:", round(check["revenue"].sum(), 2))
print("  Artists:", check["artist"].nunique())
print("  Partners:", check["platform"].nunique())
print("  Unknown country:", (check["country"] == "Unknown").sum())

print("All checks passed")
