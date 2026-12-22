# Daily North America Tech Interview Questions by Linkjob.ai

> **Real interview questions, curated daily for North American tech job seekers.** This repository tracks high-frequency interview questions reported at major North American tech companies (Google, Meta, Amazon, Microsoft, Apple, OpenAI, Stripe, Uber, Databricks and more) across **Software Engineering, Data Science & Analytics, Product Management, and Machine Learning & AI**.

Preparing for a tech interview is hard enough without guessing what gets asked. We collect recently reported questions from public candidate interview experiences, summarize each one in a single line, and link the matching Linkjob AI interview guide when we have one. **Linkjob AI is an AI interview assistant that helps you get through interviews more smoothly**, with real-time support while you interview.

<p align="center">
  <a href="https://www.linkjob.ai/?utm_source=github&utm_medium=repo&utm_campaign=tech_interview_questions">
    <img src="./static/img/linkjob-cta.svg" alt="Try Linkjob.ai — Real-Time AI Interview Assistant" width="600">
  </a>
</p>

<p align="center"><b>👉 <a href="https://www.linkjob.ai/?utm_source=github&utm_medium=repo&utm_campaign=tech_interview_questions">Get real-time AI interview assistance with Linkjob AI</a></b></p>

<!-- BROWSE_START -->
## Browse by Role

Each role has its own page listing every question, newest first. Counts update with each daily render.

| [Software Engineering (SWE)](./roles/swe.md) | [Data Science & Analytics (Data)](./roles/data.md) | [Product Management (PM)](./roles/pm.md) | [Machine Learning & AI (ML)](./roles/ml.md) |
| :---: | :---: | :---: | :---: |
| 14 questions | 11 questions | 5 questions | 8 questions |
<!-- BROWSE_END -->

<!-- UPDATE_LOG_START -->
## Daily Update Log

This repository is updated **every day**. Latest addition: **Dec 22, 2026** — 5 questions (SWE 3 · DATA 1 · PM 0 · ML 1).

| Date added | New questions | SWE | Data | PM | ML |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Dec 22, 2026** | **5** | 3 | 1 | 0 | 1 |
| Dec 21, 2026 | 5 | 2 | 1 | 0 | 2 |
| Dec 20, 2026 | 5 | 2 | 2 | 0 | 1 |
| Dec 19, 2026 | 5 | 1 | 2 | 1 | 1 |
| Dec 18, 2026 | 5 | 2 | 1 | 1 | 1 |
| Dec 17, 2026 | 6 | 2 | 2 | 1 | 1 |
| Dec 16, 2026 | 7 | 2 | 2 | 2 | 1 |
| Dec 15, 2026 | 6 | 2 | 2 | 1 | 1 |
| Dec 14, 2026 | 6 | 2 | 1 | 1 | 2 |
| Dec 13, 2026 | 4 | 2 | 0 | 1 | 1 |
<!-- UPDATE_LOG_END -->

---

> [!NOTE]
> Only interview questions added in the last 7 days are listed due to capacity constraints.
>
> For a complete list, click the following link below:

<p align="center">
  <a href="https://www.linkjob.ai/interview-questions/?utm_source=github&utm_medium=full_list&utm_campaign=tech_interview_questions">
    <img src="./static/img/full-guides-cta.svg" alt="See all interview guides on Linkjob.ai" width="560">
  </a>
</p>

## 📚 Interview Questions by Role

Each table lists the company, role/track, interview round, a concise summary of the question, a related Linkjob AI guide (when one exists), and a link to real-time AI interview assistance. Click a section to expand it, or open the matching page from [Browse by Role](#browse-by-role).

<!-- TABLE_START -->
<p align="center"><sub>Last updated: <b>Dec 22, 2026</b> · 38 questions · SWE 14 · DATA 11 · PM 5 · ML 8</sub></p>

<details open>
<summary><b>💻 Software Engineering (SWE)</b> — 14 questions</summary>

| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |
| --- | --- | --- | --- | --- | --- | --- |
| **Meta** | Senior Software Engineer (E6) | System Design | Design search for newly published status updates: design a system that lets users search status updates after they are posted, covering requirements, APIs, and data models. The same onsite loop also included a system design round on DoorDash and AI coding rounds on Word Container and friend recommendations. | [📖 Guide](https://www.linkjob.ai/interview-questions/meta-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 22 |
| **Anthropic** | Software Engineer | Phone Screen | Biased coin: given an unfair coin, simulate a fair coin. Flip twice each round; heads then tails counts as heads, tails then heads counts as tails, and if both flips are the same, redo the round. Follow-up: you are given existing code that uses that fair coin to return a number from 1 to n with equal probability; find the bug in it and fix it. | [📖 Guide](https://www.linkjob.ai/interview-questions/anthropic-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 22 |
| **Verkada** | Software Engineer | System Design | Design an ad server: campaign managers create a campaign with an ad creative and an impression budget. Ad clients request an ad, and the server returns an ad from any active campaign, or an empty response if none is active. An impression is counted only when the client confirms the ad was displayed for at least 10 seconds, and each counted impression uses one unit of the campaign's budget. Counted impressions must never exceed the budget, and a campaign whose budget is used up is no longer served. Scale: up to 1 million active campaigns and 100k ad requests per second at peak; expect to handle the atomic conditional update that enforces the budget. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 22 |
| **Rubrik** | Software Engineer | DSA | Threat-score log: given a log of words and a dictionary of sensitive words, each with a threat score, score a normal word by an exact dictionary match (0 if there is none). A word that starts with # is a hash word, where # matches any number of characters including zero, and it takes the highest score among the sensitive words it matches. Return the maximum possible threat score, the sum of the scores of all words in the log. Example: log = ["password", "crossword", "#word", "#rd", "#ard", "sword"] with scores password 10, crossword 3, sword 1, lard 4 gives 38. A reverse trie that stores the maximum score through each node is the suggested approach. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 21 |
| **Stripe** | Software Engineer | Coding | Print a monthly calendar without date libraries: given a year, month, and day, return the day of the week, knowing that January 1, 1900 was a Monday, without using built-in date or time libraries. Follow-ups: handle leap years (divisible by 4 and not by 100, or divisible by 400), then print the calendar for a given year and month. Center "MonthName Year" in a 27-character field, print the header Sun Mon Tue Wed Thu Fri Sat, and print each week on its own line with each date right-aligned in a three-character cell and cells separated by one space, showing only dates in that month, with weeks starting on Sunday. | [📖 Guide](https://www.linkjob.ai/interview-questions/stripe-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 21 |
| **Microsoft** | Software Engineer | System Design | Design a system that uses sampled production requests to detect behavioral differences in a candidate build before it receives live traffic: sample real production requests, replay the same requests against the old version and the new version, compare the responses and execution results on both sides, and flag behavior changes or potential bugs before the new version goes live. | [📖 Guide](https://www.linkjob.ai/interview-questions/microsoft-system-design-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 20 |
| **Meta** | Backend Engineer | Coding | Broken parts detection: given daily snapshots of the serial-numbered parts plugged into network devices ({day -> {device -> set of serials}}), find the broken parts that need to be returned to the vendor; a part moved to another device by a technician is not broken, and a device missing from a day's snapshot only means no data was collected. Follow-ups: what the service reports if it only wakes up on a random day, counting a part as broken only after it has been gone for K days, and what strategy you would use as the service owner. | [📖 Guide](https://www.linkjob.ai/interview-questions/meta-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 20 |
| **Bloomberg** | Software Engineer Intern | AI-Assisted Coding | AI-assisted coding loop: debug and extend an unfamiliar multi-file codebase alongside an unguarded AI coding assistant — stay in control of what the assistant modifies, write tests, and explain every change in both a small repo (Round 1) and a much larger codebase (Round 2). | [📖 Guide](https://www.linkjob.ai/interview-questions/bloomberg-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 19 |
| **Amazon** | Software Engineer (SDE Intern) | Coding | Noisy clients in API logs: given (timestamp, client_id, status_code) logs where status >= 500 is a failure, return clients in the order they first hit >= threshold failures within any window_seconds sliding window (each listed once); follow-ups cover out-of-order logs and O(n) space via time-window bucketing. | [📖 Guide](https://www.linkjob.ai/interview-questions/amazon-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 18 |
| **Amazon** | Software Engineer (SDE Intern) | Coding | Distribution center network: given a hierarchy of distribution centers as adjacency lists, find the closest common parent (LCA in an N-ary tree) of two given centers; follow-ups cover identical nodes and adding sub-connections that turn the tree into an unweighted or weighted graph (BFS / Dijkstra). | [📖 Guide](https://www.linkjob.ai/interview-questions/amazon-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 18 |
| **Google** | Software Engineer | Coding | Generate sequential license plates, then extend your solution as the interviewer adds follow-up requirements that make the approach more flexible. | [📖 Guide](https://www.linkjob.ai/interview-questions/google-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 17 |
| **Google** | Software Engineer | Coding | Car rental scheduling: find the minimum number of cars needed to cover a set of rentals (sorting + two pointers); follow-up changes the ask to returning the actual car assignments (min-heap). | [📖 Guide](https://www.linkjob.ai/interview-questions/google-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 17 |
| **Meta** | Software Engineer (E5) | System Design | Design a notification system that alerts ~1M users about a flash sale; expect deep dives on the fan-out service and queue handling. | [📖 Guide](https://www.linkjob.ai/interview-questions/meta-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 16 |
| **Meta** | Software Engineer (E5) | Coding | Merge k Sorted Lists, followed by an in-depth discussion of heap memory management. | [📖 Guide](https://www.linkjob.ai/interview-questions/meta-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=swe) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=swe) | Dec 16 |

</details>

<details>
<summary><b>📊 Data Science &amp; Analytics (Data)</b> — 11 questions</summary>

| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |
| --- | --- | --- | --- | --- | --- | --- |
| **Kikoff** | Data Scientist | Technical Screen | SQL, pandas, and an email campaign case: SQL with LAG, LEAD, and window functions, where a request for the top 3 must include ties. Pandas with GROUPBY and JOIN to calculate metrics such as CTR by dimension, starting by describing the tables and noticing that an impression column stored as object contained nonnumeric characters. Case: an email campaign run in two regions showed positive lift overall, but one region was negative and the other positive; discuss Simpson's paradox, whether you would agree if marketing wanted to launch it in all markets and why, and why randomization might give different regional sample distributions in each experimental group. Statistics: explain p-value and power, and for a given sample size find the expectation and variance when one out of every five people clicks versus when each person has a 20% probability of clicking. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 22 |
| **Meta** | Senior Data Engineer (IC6) | Phone Screen | Online grocery app phone screen: given rows of item, department, and price, find the department with the highest average price and return that department with its average. Follow-ups: design a leadership dashboard and choose its metrics, show on the dashboard whether a launched feature was a success, write out the tables and columns for the data model, and design the pipeline from raw data ingestion to serving. SQL: with purchases, products, departments, and stores, a popular product is one whose revenue today is at least twice its historical average daily revenue excluding today; return the names of the top five departments in descending order of how many popular products they have today. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 21 |
| **Harvey** | Data Scientist | Product / Metrics Case | An AI memory feature has been created: how do you measure its effectiveness? Follow-ups: memory creation goes up 20% but memory per user has not gone up, how would you investigate; the thumbs-up rate for responses has gone up but memory use is flat, what is your hypothesis; and the PM wants to use memory used as the success metric, how would you argue your position? | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 20 |
| **PlayStation** | Data Scientist | Experiment Design | A homepage banner is meant to increase sales or run a promotion, and the product team decides to use ARPU to measure success: how would you set up the experiment? Follow-ups: how to calculate ARPU, secondary and guardrail metrics, whether to launch if the primary metric and guardrails move in different directions, which statistical test to use for ARPU vs. a percentage metric when ARPU is skewed by heavy spenders, and how to explain an overall negative ARPU that shows positive lift in every individual region. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 20 |
| **Meta** | Data Engineer | SQL | Given signups(user_id, signup_ts) and events(user_id, event_ts, event_name), calculate Day 7 retention by UTC signup date (counting users who opened the app exactly 7 calendar days after signup and excluding incomplete cohorts); follow-ups cover retaining users with no events (LEFT JOIN) and deduplicating multiple opens on Day 7. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 19 |
| **Amazon** | Data Scientist | ML & NLP Fundamentals | Rapid-fire ML and NLP fundamentals: compare collaborative filtering vs. content-based filtering, intuitively explain the mathematical formulation of GRPO (Group Relative Policy Optimization), and defend modeling choices from past research projects. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 19 |
| **Apple** | Data Scientist | Case Study & Coding | Build and implement a time-series forecast for supply and demand planning: walk through data exploration, method selection, and demand-variation drivers, present the reasoning to a business audience, and code the approach; follow-ups probe past project data pipelines, preprocessing, and model monitoring. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 18 |
| **Meta** | Data Scientist | SQL / Analytics (AI-assisted) | Fraud analysis across three tables (platform reports, model data, experiment logs): find the platform where reports declined (April much lower than January) and analyze why; two tables share no join key, so assumptions must be discussed with the interviewer. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 17 |
| **Uber** | Senior Data Scientist | Product / Metrics Case | Evaluate the business impact of a lower ETA. Follow-up: how would you evaluate it if you cannot run a switchback experiment? | [📖 Guide](https://www.linkjob.ai/interview-questions/uber-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=data) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 17 |
| **Uber** | Senior Data Scientist | Product / Metrics Case | Design a system (metrics + intervention) to help drivers or riders when the actual ETA turns out greater than the expected ETA. | [📖 Guide](https://www.linkjob.ai/interview-questions/uber-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=data) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 16 |
| **Airbnb** | Senior Data Scientist | Product Case | Two case scenarios, improving search and holding conferences in certain cities; for each, define how you would measure business impact. | [📖 Guide](https://www.linkjob.ai/interview-questions/airbnb-hackerrank-questions/?utm_source=github&utm_medium=blog_link&utm_campaign=data) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 16 |

</details>

<details>
<summary><b>🧭 Product Management (PM)</b> — 5 questions</summary>

| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |
| --- | --- | --- | --- | --- | --- | --- |
| **Microsoft** | Principal Product Manager | Product Strategy & Design | Choose a product you like, explain how you would change or improve it, and lay out how you would drive revenue from those changes; paired with behavioral deep dives on shifting product strategy and prioritization. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=pm) | Dec 19 |
| **Google** | Product Manager | Product Case | Live product case: improve onboarding for a scheduling app — segment users, map funnel drop-offs, prioritize interventions, define success metrics, and defend product tradeoffs under pushback. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=pm) | Dec 18 |
| **Meta** | Product Manager | Product Sense | Design a travel product for Facebook: cover the business case, user pain points and tradeoffs, and justify which users and solutions you prioritize. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=pm) | Dec 17 |
| **Meta** | Product Manager | Execution / Metrics | Investigate a 20% drop in ad revenue: pick the metrics you would look at, diagnose the cause, and explain what you would do next. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=pm) | Dec 16 |
| **Airbnb** | Product Manager | Product Sense | How would you grow Airbnb's Experiences vertical? | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=pm) | Dec 16 |

</details>

<details>
<summary><b>🤖 Machine Learning &amp; AI (ML)</b> — 8 questions</summary>

| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |
| --- | --- | --- | --- | --- | --- | --- |
| **Zoox** | Machine Learning Engineer | Phone Screen | ML fundamentals plus vectorized PyTorch: common causes of NaN loss during neural network training and how to debug it; whether binary classification accuracy can be used directly as a loss function; how to identify and address overfitting; walk through a single Transformer block; BatchNorm vs. LayerNorm and why Transformers typically use LayerNorm; how multi-head attention works, why the query-key dot product is scaled before softmax, and what happens if the scaling is removed; how to choose the batch size and its trade-offs. Coding on agent trajectories of shape (N, M+1, 2): recenter each trajectory so the agent's initial location becomes (0, 0) while preserving relative movements; for a target distance, return the index of the position exactly that Euclidean distance from the initial location, or otherwise the closest one, computing the distance manually; then extend it to process K target distances in parallel. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 22 |
| **Apple** | Machine Learning Engineer (New Grad) | Technical Screen + Onsite | Video computer vision loop: in the technical screen, check whether a node exists in a complete binary tree and then count the nodes, with O(log n) and O(log^2 n) approaches expected. Onsite problems included generating random points, applying a simple scaling and translation, and fitting a plane to the points; given a camera's intrinsic and extrinsic parameters, deciding whether the camera can see a 3D point; serializing and deserializing a binary tree; implementing 3D Gaussian Splatting rasterization, including sorting and calculating the opacity at a pixel; and a product design question on how to use Apple products to figure out what size shoes someone wears. | [📖 Guide](https://www.linkjob.ai/interview-questions/apple-machine-learning-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 21 |
| **Upstart** | Applied Scientist | Technical Screen | Particle decay: each of 100 independent particles has a 1/2 chance of decaying each day. Compute the probability that at least one particle is still present after ten days, then write code to simulate it. Follow-up: the daily decay probability is a random variable drawn from U(0, 1), shared by all particles and redrawn each day. Does the probability that at least one particle survives ten days go up or down? Then code that simulation too. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 21 |
| **Upstart** | Applied Scientist | Simulation / Coding | Book genre rating simulation: a system with 10 genres picks one genre each day, and a provided function returns a rating drawn from a normal distribution (clipped to 0-10) whose parameters are unknown for each genre. Task 1: over N = 1000 days, compute the cumulative total of the ratings drawn and maintain each genre's pick count and average rating. Task 2: choose a strategy that maximizes the cumulative rating over the 1000 days, then write a Monte Carlo simulation to check it. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 20 |
| **NVIDIA** | Senior Software Engineer, LLM Applications | ML System Design | Design a distributed training system for a trillion-parameter language model, covering GPU utilization, parallelism strategies (data, tensor, pipeline), memory bottlenecks, and compute efficiency under the hood. | [📖 Guide](https://www.linkjob.ai/interview-questions/nvidia-deep-learning-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 19 |
| **Tesla** | Senior Machine Learning Engineer | Coding & ML | Construct a binary tree from its preorder and inorder traversals (coding round with careful index bookkeeping), paired with an ML deep dive defending past model design decisions, evaluation methodology, and measured production results. | [📖 Guide](https://www.linkjob.ai/interview-questions/tesla-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 18 |
| **Google** | Machine Learning Engineer | ML System Design | Design a real-time recommendation system; expect probes on cold start, monitoring and model iteration, latency optimization (caching, near-line serving) and the latency vs. accuracy tradeoff. | [📖 Guide](https://www.linkjob.ai/interview-questions/google-machine-learning-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 17 |
| **OpenAI** | Machine Learning Engineer | ML Coding | Point light source hitting a 1D plane: write a random sampler for landing points, compare the sampled distribution with the given theoretical PDF, then recover the light source position from samples (maximum log-likelihood). | [📖 Guide](https://www.linkjob.ai/interview-questions/openai-ml-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 16 |

</details>
<!-- TABLE_END -->

## 🗂️ How to Use This Repository

1. **Pick your role** in [Browse by Role](#browse-by-role) (SWE, Data, PM, or ML) and scan the latest questions on that page.
2. **Open the Related Guide** for a deeper, company-specific breakdown of the interview process and questions.
3. **Practice out loud**, and use **Linkjob AI**, an AI interview assistant that helps you get through interviews more smoothly with real-time support.
4. ⭐ **Star this repo** to keep the daily updates in your GitHub feed.

## 🔁 Update Schedule

- New questions are added **daily**.
- This README and the dedicated pages in [`roles/`](./roles/) are regenerated from [`data/questions.json`](./data/questions.json) by [`scripts/render_readme.py`](./scripts/render_readme.py). Question tables stay between the `TABLE_START` and `TABLE_END` markers. The Browse by Role bar, Daily Update Log, and FAQ are refreshed from the same file.

<!-- FAQ_START -->
## FAQ

### Where can I find 2026 North America tech interview questions?

This repository lists **2026 North America tech interview questions** reported at major tech companies, including Google, Meta, Amazon, Microsoft, Apple, OpenAI, Stripe, Uber, and Databricks. Each row is a one-line summary of a publicly shared candidate experience, plus a Linkjob AI guide when one matches.

### How are questions curated every day?

New questions are added **daily** from public interview write-ups, stored in [`data/questions.json`](./data/questions.json), and published here by [`scripts/render_readme.py`](./scripts/render_readme.py). The [Daily Update Log](#daily-update-log) shows how many questions were added on each date, broken out by role.

### Which roles are covered?

Four roles: [Software Engineering (SWE)](./roles/swe.md), [Data Science & Analytics (Data)](./roles/data.md), [Product Management (PM)](./roles/pm.md), and [Machine Learning & AI (ML)](./roles/ml.md).

### How can I practice these questions?

Pick a role, read the latest questions, and open the related guide when it is listed. For real-time help during practice, use [Linkjob AI](https://www.linkjob.ai/?utm_source=github&utm_medium=faq&utm_campaign=general), an AI interview assistant that helps you get through interviews more smoothly.
<!-- FAQ_END -->

## 🙌 Contributing

Interviewed recently? Open an issue or pull request with the company, role, round and the question you were asked (please don't share confidential material). We'll review it and add it to the list.

## ⚠️ Disclaimer

Questions are paraphrased summaries of publicly shared candidate interview experiences and are provided for interview preparation only. Company names and trademarks belong to their respective owners; this repository is not affiliated with or endorsed by any of the companies listed.

---

<p align="center">
  Built with ❤️ by <a href="https://www.linkjob.ai/?utm_source=github&utm_medium=footer&utm_campaign=tech_interview_questions"><b>Linkjob.ai</b></a> — an AI interview assistant that helps you get through interviews more smoothly.
</p>
