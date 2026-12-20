#!/usr/bin/env sh
# Kevin Hillstrom's public MineThatData E-Mail Analytics Challenge data (2008), 64,000 rows.
set -e
mkdir -p data
curl -L -o data/hillstrom.csv "http://www.minethatdata.com/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv"
