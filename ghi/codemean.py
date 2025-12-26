import pandas as pd

# baca data
df = pd.read_csv("ghi.txt", sep="\t")

# gabungkan date dan time
df['datetime'] = pd.to_datetime(df['date'] + ' ' + df['time'])

# ubah date ke datetime (untuk group harian)
df['date'] = pd.to_datetime(df['date'])

# tentukan kolom numerik yang akan dirata-ratakan
# (lat dan lon tidak ikut dirata-ratakan)
data_cols = [col for col in df.select_dtypes(include='number').columns 
             if col not in ['latitude', 'longitude']]

# group per hari + lokasi
daily = (
    df.groupby(['date', 'latitude', 'longitude'])[data_cols]
      .mean()
      .reset_index()
)

daily = daily.sort_values(
    by=['date', 'latitude', 'longitude'],
    ascending=[True, False, True]
)

# daftar kolom variabel (bukan lat/lon)
var_cols = [col for col in daily.columns if col not in ['date', 'latitude', 'longitude']]

# format hanya kolom variabel
daily[var_cols] = daily[var_cols].round(3)

# simpan ke file txt
daily.to_csv(
    "ghi_harian.txt",
    sep="\t",
    index=False,

)

print("File ghi_harian.txt berhasil dibuat")
