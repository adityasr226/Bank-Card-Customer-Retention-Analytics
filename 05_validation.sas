/* Independent check in SAS (SAS OnDemand for Academics works). Set your folder path. */
%let path=/home/your_user/retention;
proc import datafile="&path/scores.csv" out=scores dbms=csv replace;
  guessingrows=max;
run;
proc means data=scores n nmiss mean min max; run;
proc freq data=scores; tables risk_band*churned / nocol nopercent; run;
proc logistic data=scores;
  model churned(event='1') = age tenure_months products monthly_spend txn_count complaints;
run;
