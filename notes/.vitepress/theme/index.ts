import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import { h } from 'vue'
import PyRunner from './PyRunner.vue'
import CppRunner from './CppRunner.vue'
import PdfButton from './PdfButton.vue'
// 『딥러닝의 이론적 배경』 한↔영 전환 링크 (영문판 쪽이 있을 때만 보인다).
import DlbookLangSwitch from './DlbookLangSwitch.vue'
import { reloadAcrossParts } from './parts'
import './custom.css'
// 『딥러닝의 이론적 배경』 웹판 (notes/dlbook/) 전용 스타일.
import './dlbook.css'
// W13 interactive notes: playground components (animations with adjustable settings).
import './playground/playground.css'
import MlpFlow from './playground/MlpFlow.vue'
import Conv1dPlay from './playground/Conv1dPlay.vue'
import Window2dPlay from './playground/Window2dPlay.vue'
import CompGraphPlay from './playground/CompGraphPlay.vue'
import BackpropPlay from './playground/BackpropPlay.vue'
import GdPlay from './playground/GdPlay.vue'
import SoftmaxPlay from './playground/SoftmaxPlay.vue'
// AI융합개론 강의 노트: playground components.
import NextWordPlay from './playground/NextWordPlay.vue'
import McpNeuron from './playground/McpNeuron.vue'
import AiMapPlay from './playground/AiMapPlay.vue'
import BanditPlay from './playground/BanditPlay.vue'
import RpePlay from './playground/RpePlay.vue'
import PerceptronPlay from './playground/PerceptronPlay.vue'
import OverfitPlay from './playground/OverfitPlay.vue'
import WordMapPlay from './playground/WordMapPlay.vue'
import TokenPlay from './playground/TokenPlay.vue'
import AttentionPlay from './playground/AttentionPlay.vue'
import TempPlay from './playground/TempPlay.vue'
import HtmlLayersPlay from './playground/HtmlLayersPlay.vue'
import ModelCardPlay from './playground/ModelCardPlay.vue'
import SizePlay from './playground/SizePlay.vue'
import ChineseRoomPlay from './playground/ChineseRoomPlay.vue'
import DelegatePlay from './playground/DelegatePlay.vue'
import AveragePlay from './playground/AveragePlay.vue'

export default {
  extends: DefaultTheme,
  // Render the default layout, then inject a floating "Save as PDF" button
  // into the built-in `layout-bottom` slot so it appears on every notes page.
  Layout() {
    return h(DefaultTheme.Layout, null, {
      'layout-bottom': () => h(PdfButton),
      'doc-before': () => h(DlbookLangSwitch),
    })
  },
  enhanceApp({ app, router }) {
    // 따로 빌드한 부분(강의노트·책 한국어판·책 영문판) 사이의 이동은 쪽을 새로 불러온다.
    reloadAcrossParts(router)
    // Reuse the same interactive Python runner used in the Slidev decks.
    app.component('PyRunner', PyRunner)
    // C++ 실습 러너 (원격 컴파일 API, 자료구조 노트용).
    app.component('CppRunner', CppRunner)
    // 인터랙티브 Playground (인공지능수학 W13 · 신경망의 데이터 흐름).
    app.component('MlpFlow', MlpFlow)
    app.component('Conv1dPlay', Conv1dPlay)
    app.component('Window2dPlay', Window2dPlay)
    app.component('CompGraphPlay', CompGraphPlay)
    app.component('BackpropPlay', BackpropPlay)
    app.component('GdPlay', GdPlay)
    app.component('SoftmaxPlay', SoftmaxPlay)
    // 인터랙티브 Playground (AI융합개론 W2 · 다음 말 고르기, W3 · 문턱값 뉴런).
    app.component('NextWordPlay', NextWordPlay)
    app.component('McpNeuron', McpNeuron)
    app.component('AiMapPlay', AiMapPlay)
    app.component('BanditPlay', BanditPlay)
    app.component('RpePlay', RpePlay)
    app.component('PerceptronPlay', PerceptronPlay)
    app.component('OverfitPlay', OverfitPlay)
    app.component('WordMapPlay', WordMapPlay)
    app.component('TokenPlay', TokenPlay)
    app.component('AttentionPlay', AttentionPlay)
    app.component('TempPlay', TempPlay)
    app.component('HtmlLayersPlay', HtmlLayersPlay)
    app.component('ModelCardPlay', ModelCardPlay)
    app.component('SizePlay', SizePlay)
    app.component('ChineseRoomPlay', ChineseRoomPlay)
    app.component('DelegatePlay', DelegatePlay)
    app.component('AveragePlay', AveragePlay)
  },
} satisfies Theme
