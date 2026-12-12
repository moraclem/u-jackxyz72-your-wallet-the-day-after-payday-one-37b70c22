# Your Wallet the Day After Payday: One Honest Line

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/moraclem/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/moraclem/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

One honest line in the wallet's own voice, the day after payday: fat with
the paycheck at 9 a.m., spent by lunch on $412 "investment" shoes that now
have more cushioning than the wallet does.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Writes the single line (133 characters, UTF-8) to `/output/entry.txt`,
creating `/output` if needed, and refuses to write if the line ever leaves
the 1–200 character gate. Pure standard library, deterministic, no inputs,
no network.
