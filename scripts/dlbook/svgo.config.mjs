// 웹판 그림(SVG) 최적화 설정. tex2vitepress.py 가 그림을 만들 때마다 svgo 에 넘긴다.
// 좌표를 소수 둘째 자리로 줄이고 중복 정의를 정리한다. 벡터는 그대로이고 화면에서 구별되는 차이는 없다.
// svgo 4 기준 (preset-default 가 viewBox 를 지우지 않는다).
export default {
  multipass: true,
  floatPrecision: 2,
  plugins: ['preset-default'],
}
