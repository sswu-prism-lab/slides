<script setup>
// 『딥러닝의 이론적 배경』 한↔영 전환 링크.
// 영문판 쪽(/en/dlbook/…)에는 언제나 같은 자리의 한국어 쪽 링크를, 한국어 쪽(/dlbook/…)에는
// 그 쪽의 영문판이 있을 때만 영문 링크를 단다. 영문판 쪽 목록은 변환기(--lang en)가
// ../dlbook-en.pages.json 으로 만든다. 한국어 쪽을 다시 변환하지 않아도 링크가 생긴다.
import { useData, withBase } from 'vitepress'
import { computed } from 'vue'
import enPages from '../dlbook-en.pages.json'

const { page } = useData()
const EN = new Set(enPages)

function href(prefix, key) {
  // "ch06/index" → "/…/ch06/", "index" → "/…/", "ch06/6-1" → "/…/ch06/6-1"
  const path = key === 'index' ? '' : key.replace(/(^|\/)index$/, '$1')
  return withBase(prefix + path)
}

const target = computed(() => {
  const rel = (page.value.relativePath || '').replace(/\.md$/, '')
  if (rel.startsWith('en/dlbook/')) {
    return { href: href('/dlbook/', rel.slice('en/dlbook/'.length)), label: '한국어', lang: 'ko' }
  }
  if (rel.startsWith('dlbook/')) {
    const key = rel.slice('dlbook/'.length)
    if (EN.has(key)) return { href: href('/en/dlbook/', key), label: 'English', lang: 'en' }
  }
  return null
})

// <html lang> 은 config.mts 의 locales(en)가 맞춘다.
</script>

<template>
  <div v-if="target" class="dl-langswitch">
    <a :href="target.href" :lang="target.lang" :hreflang="target.lang">{{ target.label }}</a>
  </div>
</template>
