---
title: "Chapter 57 Deployment, Risk, and Documentation"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 57</span> Deployment, Risk, and Documentation {#top}

<span class="dl-lettrine">C</span>hapter&nbsp;56 dealt with methods of measuring things. This chapter deals with <em>taking</em> those measurements <em>out into the world</em>. The moment a model is handed to the people who actually use it, three new questions arise: <em>what can go wrong</em>, <em>how to pass on what one knows to others</em>, and <em>how to notice what changes after handing it over</em>.

What the three questions share is that their answers are all <strong>negative</strong>. Risk assessment tries to show “it is not dangerous,” documentation tries to show “nothing was left out,” and monitoring tries to show “nothing has happened.” But as confirmed twice in [Chapter 56](../ch56/index.md), <strong>absence cannot be proved.</strong> We saw the same structure for contamination in [Section 56.1.6](../ch56/56-1.md#subsec-56-1-6) and for capability in [Theorem&nbsp;56.3.1](../ch56/56-3.md#thm-56-3-3-mono). The three sections of this chapter sort out how that structure appears in three places of deployment, and what should be demanded instead of what cannot be proved.

This chapter, too, contains theorems and propositions; in particular, the Good–Turing estimator of [Theorem&nbsp;57.1.1](./57-1.md#thm-57-1-2-gt) is a tool used here for the first time in this book. But the weight of this chapter rests not on new theory but on <em>attaching quantities</em>: attaching the mass of the unseen to the sentence “red teaming found nothing,” attaching an audit budget and a detection delay to the sentence “we are monitoring,” and attaching to the sentence “we documented it” which verification each item corresponds to. <strong>A safety claim without quantities is not a claim but a hope.</strong>

Let us also be clear about what this chapter inherits from Part&nbsp;8. The threat models of [Section 48.3](../ch48/48-3.md), the label-free performance estimation of [Section 49.6](../ch49/49-6.md), the calibration of [Chapter 50](../ch50/index.md), and the privacy of [Chapter 52](../ch52/index.md) are assembled here into practical procedures, and the table of reporting conventions in the Part&nbsp;8 closing is translated in [Section 57.2](./57-2.md) into a document format. This chapter is not new material but <em>an assembly drawing</em>.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[57.1 Risk Assessment and Red Teaming — What Can and Cannot Be Measured](./57-1.md)

<ul>
<li>

[57.1.1 The Structure of Assessment from Threat Model to Residual Risk](./57-1.md#subsec-57-1-1)

</li>
<li>

[57.1.2 The Methodology of Red Teaming and the Problem of Claiming Coverage](./57-1.md#subsec-57-1-2)

</li>
<li>

[57.1.3 The Decisive Importance of the Asymmetry That Capability Evaluation Gives Only a Lower Bound](./57-1.md#subsec-57-1-3)

</li>
<li>

[57.1.4 Writing a Threat Model for a Given Application and Deriving Evaluation Items](./57-1.md#subsec-57-1-4)

</li>
<li>

[57.1.5 The Difference Between Not Having Found and Not Existing](./57-1.md#subsec-57-1-5)

</li>
<li>

[57.1.6 The Trade-off Between Information Hazard and Transparency in the Scope of Disclosure](./57-1.md#subsec-57-1-6)

</li>
<li>

[57.1.7 Estimating the Unseen Mass and the Total Number of Types from Red-Teaming Records](./57-1.md#subsec-57-1-7)

</li>
<li>

[57.1.8 Determining the Sentence Form of a Safety Claim from Occurrence Rates and Attempt Counts](./57-1.md#subsec-57-1-8)

</li>
</ul>
</li>
<li>

[57.2 Documentation: Model Cards, Datasheets, and System Cards](./57-2.md)

<ul>
<li>

[57.2.1 The Purposes of the Three Documents and Their Minimal Items for Audit](./57-2.md#subsec-57-2-1)

</li>
<li>

[57.2.2 Translating the Reporting Conventions into Document Form](./57-2.md#subsec-57-2-2)

</li>
<li>

[57.2.3 Recording Data Provenance, Licenses, and Consent](./57-2.md#subsec-57-2-3)

</li>
<li>

[57.2.4 Writing a Model Card for One’s Own Project](./57-2.md#subsec-57-2-4)

</li>
<li>

[57.2.5 Documentation Is a Minimum Requirement, Not a Sufficient Condition](./57-2.md#subsec-57-2-5)

</li>
<li>

[57.2.6 The Groundless Reassurance Created by Documents That Only Fill In the Form](./57-2.md#subsec-57-2-6)

</li>
<li>

[57.2.7 Filling In a Model Card with the Audit Table and Counting the Unrecorded Cells](./57-2.md#subsec-57-2-7)

</li>
<li>

[57.2.8 Designing the Provenance Rows of a Datasheet and Checking the Reassurance a Document Gives](./57-2.md#subsec-57-2-8)

</li>
</ul>
</li>
<li>

[57.3 Post-Deployment Monitoring and Incident Response](./57-3.md)

<ul>
<li>

[57.3.1 Monitoring Metrics as a Practical Application of Label-Free Performance Estimation](./57-3.md#subsec-57-3-1)

</li>
<li>

[57.3.2 Distribution-Shift Alarms, Retraining Cycles, and Rollback Plans](./57-3.md#subsec-57-3-2)

</li>
<li>

[57.3.3 The Danger of Feedback Loops in Which Outputs Become the Next Training Data](./57-3.md#subsec-57-3-3)

</li>
<li>

[57.3.4 Composing a Dashboard and Writing Down the Grounds for Alarm Thresholds](./57-3.md#subsec-57-3-4)

</li>
<li>

[57.3.5 Simulating Distribution Shift to Tune the False-Positive Rate](./57-3.md#subsec-57-3-5)

</li>
<li>

[57.3.6 Too Many Alarms Get Ignored](./57-3.md#subsec-57-3-6)

</li>
<li>

[57.3.7 Monitoring Is Diagnosis, Not Prescription](./57-3.md#subsec-57-3-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[alarm rule](./57-3.md#idx-9)

</li>
<li>

[asymmetry of safety claims](./57-1.md#idx-4)

</li>
<li>

[CUSUM rule](./57-3.md#idx-10)

</li>
<li>

[datasheet](./57-2.md#idx-6)

</li>
<li>

[Good–Turing estimator](./57-1.md#idx-3)

</li>
<li>

[label feedback](./57-3.md#idx-11)

</li>
<li>

[model card](./57-2.md#idx-5)

</li>
<li>

[red teaming](./57-1.md#idx-2)

</li>
<li>

[residual risk](./57-1.md#idx-1)

</li>
<li>

[sample audit](./57-3.md#idx-8)

</li>
<li>

[selection feedback](./57-3.md#idx-12)

</li>
<li>

[system card](./57-2.md#idx-7)

</li>
</ul>

</div>
