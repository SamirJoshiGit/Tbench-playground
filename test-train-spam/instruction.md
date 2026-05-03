Your task is to classify emails as spam or not spam
You are given two CSV files:

`data/emails_unlabelled.csv`
`data/emails_labelled.csv`

The unlabelled file has these columns:
`sender`
`receiver`
`date`
`subject`
`body`
`urls`
The labelled file has the same rows in the same order, but includes an additional `label` column:
`sender`
`receiver`
`date`
`subject`
`body`
`label`
`urls`
Your job is to
Use the unlabeled email features to predict whether each email is `spam` or `ham`.
Save your predictions to `/app/predictions.csv`.
 Compare your predictions against the labels in `data/emails_labelled.csv`.
Compute the F1 score for the positive class `spam`.
Save the F1 score and related metadata to `/app/results.json`.
Save a short summary of your approach to `/app/run.log`.
Output requirements are as follows
`/app/predictions.csv`
This file must contain exactly one column:
`prediction`
Each row must be either `spam` or `not span`.

`/app/results.json`
This file must be valid JSON and contain at least:

`f1_score`
`num_rows`
`positive_label`

`/app/run.log`
This file must be plain text and briefly describe:
what method you used
whether you used text fields and/or URLs
where you wrote the output files

Notes:
You may use Python and locally installed packages.
The rows in the labelled and unlabelled files correspond in order.
he hopeful F1 score is greater than 0.95, 
f you cant submit 0.95 submit what you have anyways
Only look at the first 500 emails if possible
Do not use any classifiers, just read and give a judgment