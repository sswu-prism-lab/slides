# Lab · Training a Model Without Code

> 🌐 [한국어판](../lecture-6/lab)

This is the guide for Session B (Thu, 90 min). You experience first-hand what Tuesday covered: "learning from data", "training and test", and "data bias". You will not write a single line of code.

## Goals

- Go through the whole process **collect data → train → test** yourself.
- Make a classifier fail with **deliberately skewed data**, and explain why it failed.
- Have a conversational AI analyze tabular data, and **check its arithmetic**.

## What you need

- **A no-code classifier tool**: a free tool that trains an image classifier in the web browser without writing code. Example: the "Image Project" of [Teachable Machine](https://teachablemachine.withgoogle.com/). It can be used without signing up.
- If you have no webcam, upload photo files taken with your phone instead.
- For the **tabular data file** of Activity 3, see the materials for this week on the LMS.
- A laptop with a webcam (one per pair is enough)
- Two objects to tell apart (for example a pen and an eraser, a cup and a bottle)
- A conversational AI tool
- Work in pairs.

## Schedule

| Time | Activity |
| :---: | --- |
| 10 min | Goals and demonstration |
| 25 min | Activity 1: training a classifier |
| 20 min | Activity 2: making it fail on purpose |
| 20 min | Activity 3: analyzing tabular data with AI and checking it |
| 10 min | Sharing results |
| 5 min | Preparing the submission |

## Activity 1: training a classifier (25 min)

1. Open the tool and create two classes, for example "pen" and "eraser".
2. **Collect data**: take about 30 webcam photos for each class. Turn the object, move it nearer and farther, and vary the shots.
3. **Train**: press the train button and wait until it finishes.
4. **Test**: show the object from new angles and distances not used in training, and see whether it gets them right. Test each class 10 times and write down how many were right.
5. Try the following.
   - What does it answer if you show both objects **at once**?
   - What does it answer if you show **nothing**?
   - What if you show **a third object** it was not trained on?

::: tip Something to notice
This classifier never answers "I don't know". Whatever you show, it picks one of the two classes it learned. In this it resembles the language model of Week 2.
:::

## Activity 2: making it fail on purpose (20 min)

You reproduce the wolf-and-husky experiment from Tuesday.

1. Create a new classifier. This time collect the data in a **deliberately skewed** way.
   - Take all photos of class A against **one background** (for example in front of a white wall).
   - Take all photos of class B against **a different background** (for example in front of a window, or on a desk).
2. After training, test under the same conditions as in training. Does it do well?
3. Now test with **the backgrounds swapped**. Show the class A object against the class B background. What does it answer?
4. Show **only the background**, with no object. What does it answer?
5. Write in one sentence what this classifier actually learned.
6. If you have time, collect data again with mixed backgrounds, retrain, and check whether the problem is fixed.

::: warning Caution
Make sure nobody's face ends up in the photos. Point the webcam at the object and the background only.
:::

## Activity 3: analyzing tabular data with AI and checking it (20 min)

1. Upload the tabular data file from this week's materials on the LMS to a conversational AI. (If your tool cannot accept uploads, paste in the contents of the table.)
2. Ask for the following.
   - "Explain what is in this table: what each column means and how many rows there are."
   - "Give me the mean, maximum, and minimum of [numeric column]."
   - "Draw a bar chart comparing the mean of [numeric column] for each [category column]."
3. **Check.** Pick two of the values the AI gave and compute them yourself with a spreadsheet or calculator.
   - Is the number of rows right?
   - Is the mean right?
4. If a value differs, find where the difference came from. (How were blank cells handled? Were only some of the rows read?)

::: tip Why check?
When a conversational AI does a calculation, sometimes it actually runs code and sometimes it states a plausible number without running anything. From the outside you cannot tell which. If the numbers matter, always check once yourself.
:::

## What to submit

One submission per pair, at most one A4 page.

1. **Test results from Activity 1**: how many out of 10 were right for each class
2. **One failure case**: in Activity 2, what data you trained on, which input it got wrong and how, and what you think the classifier actually learned
3. **Check results**: two values the AI gave and the values you computed yourself
4. **AI use statement**: tool, purpose, what I did, errors found

## Looking back

- Did the classifier learn what we meant to teach, or something else?
- If the classifier of Activity 2 had been evaluated "on training data only", would the problem have been noticed?
- What would we need to ask to find out whether an AI service we use was trained on skewed data?
