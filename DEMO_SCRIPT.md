# Demo script: NationShield: a Case Study in Bias

Video: [DEMO_VIDEO.mp4](./DEMO_VIDEO.mp4) (46 s, Real Output)

| Time | On screen | Narration |
|---|---|---|
| 0:00-0:07 | Title card | This prototype scores people for security risk. I tested its rules, and the result is a good lesson in what not to build. |
| 0:07-0:14 | Architecture diagram | It checks an identity number in a mock database, guesses nationality from face and voice, and adds up a risk score. |
| 0:14-0:21 | The guesses are random | Without its model server, the nationality guess is simply random. Nothing about the person is measured. |
| 0:21-0:32 | Testing the score for bias | I scored the same person, with every identity check passed, and changed only the nationality. The risk level moves from low to medium. That is discrimination, written into the rules. |
| 0:32-0:38 | Where it comes from | The cause is this table, which gives every nationality a fixed risk number, with no evidence behind it. |
| 0:38-0:46 | How to run and status | My conclusion: do not use this on real people. A fair version would check documents only, and drop nationality completely. |

<!-- detailed-video:start -->
## Detailed video

Video: [DEMO_VIDEO_DETAILED.mp4](./DEMO_VIDEO_DETAILED.mp4) (3:09, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Same person. Different nationality. Higher risk. | Every identity check was passed, and only the nationality changed. That is discrimination, written as code, and this video shows where. |
| 0:09 | A machine that judges people | This prototype screens people, for example at a border. It gives each person a risk score. |
| 0:15 | A machine that judges people | The number looks neutral. In this video, I show from its own code why it is not, and why nobody should use it. |
| 0:23 | What it can do | These are the main features. Identity check against a mock database. Rule-based risk score. |
| 0:30 | What it can do | Also: watchlist page. Bias check of the rules. |
| 0:36 | Architecture | There is a web app for the officer. |
| 0:38 | Architecture | It checks an identity number, the face and the voice. |
| 0:42 | Architecture | All of that becomes one risk score on a dashboard. |
| 0:46 | One run, step by step | Here is one run, step by step. Enter an identity number. Look it up in the mock database. Guess nationality from face and voice. |
| 0:56 | One run, step by step | Then: add up fixed scores. Show a risk level. |
| 1:01 | How the code is organised | The code has 5 main parts: app, risk rules, face guess, ID check and mock data. |
| 1:07 | How the code is organised | The best place to start reading is the first one. Its job: streamlit pages. |
| 1:13 | The table at the centre | Here is the problem. Each nationality has a fixed risk number. |
| 1:18 | The table at the centre | There is no source and no data behind it. Somebody typed it in. |
| 1:24 | How the score is made | Everybody starts at zero point two. A failed check adds points, which is still reasonable. |
| 1:30 | How the score is made | But then the nationality is added, even if every check was passed. |
| 1:35 | The same person, five nationalities | I test it with one person, who passed every check. Only the nationality changes. |
| 1:41 | The same person, five nationalities | The level goes from low to medium. That is discrimination, written as code. |
| 1:47 | And the nationality is a guess | It should come from the face. But nobody can read a nationality from a face. |
| 1:53 | And the nationality is a guess | Without its model, the code simply picks one at random, and adds a random confidence. |
| 1:59 | One photo, five answers | The same photo gets different answers, each with a confident number. |
| 2:03 | What we can learn | Test a system with two people who differ in only one thing. If the result changes, that thing matters. |
| 2:10 | What we can learn | Many laws forbid such a decision. In Europe, rules for artificial intelligence are very strict here. |
| 2:17 | Design choices | Why is it built this way? Kept as a case study. |
| 2:22 | Design choices | Another choice: the bias check can be repeated with the code shown. |
| 2:27 | Size and tools | It is built with Python, Streamlit, SQLite and OpenCV. |
| 2:31 | Size and tools | In total, it has about 1,790 lines of code in 28 files. There are no automated tests yet. |
| 2:41 | What a reviewer should know | Do not repair this score. Remove it. Checking a document is fine, judging a nationality is not. |
| 2:48 | What a reviewer should know | The dashboard shows fixed sample numbers, and the README describes a different project. |
| 2:54 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 2:59 | Run it yourself | Its status today: walkthrough, not suitable for real use. |
| 3:04 | Closing card | I keep this project only as an example of what to refuse. |

<!-- detailed-video:end -->
