# 업무 메일·메시지 글쓰기 기준

ai-echo가 업무 채널 초안을 쓸 때(`draft`, `say`)와 이미 쓴 글을 다듬을 때(`trim`) 따르는 기준이다. 절차는 SKILL.md 12-1, 근거는 이 파일이다. 원칙마다 출처 식별자([G1] 등)를 붙였고, 출처 목록은 맨 끝에 있다.

## 0. 한 줄

**「이 문장이 없으면 읽는 사람이 다르게 행동하거나 판단하는가?」** 아니면 뺀다. 다만 빼면 맥락이나 근거가 사라지거나 무례해지는 문장은 남긴다.

정부(미국 연방 plain language, 영국 GOV.UK, 미 육군), 글로벌 기업(Microsoft, Google, GitLab), 한국 공공언어 기준(국어기본법, 행정안전부, 국립국어원), 국내 IT 기업(토스, 카카오)이 표현만 다를 뿐 같은 기준을 쓴다. 기준은 분량이 아니라 필요다.

## 1. 쓰기 전에: 상대가 무엇을 하는가

- 상대가 이 메일을 읽고 **무엇을 하거나 정해야 하는지** 한 줄로 정한다. 이 한 줄이 이후 모든 문장의 필요성을 재는 기준이다.
  - 「Publish only what's needed to meet that user need and nothing more.」 [G2]
  - 「Give customers just enough information to make decisions confidently.」 [G5]
  - 읽는 사람은 「이 메일이 나에게 무슨 영향이 있나」를 알고 싶어 한다. [G4]
- 상대 메일에 답하는 경우, 상대가 던진 질문을 목록으로 뽑는다. 이 목록이 답의 뼈대다.

## 2. 구조

| 규칙 | 근거 |
|---|---|
| 결론과 요청을 첫 문단에 둔다(BLUF, bottom line up front) | 미 육군 AR 25-50 1-36 [G3], GOV.UK frontload [G2], Microsoft 「Get to the point fast」 [G5], GitLab 「write the answer at the top」 [G7] |
| 상대 질문에 답할 때는 상대의 번호와 순서를 따른다. 항목이 여럿이면 번호를 붙인다 | GitLab 「If you have multiple points … number them」 [G7] |
| 한 메일에는 한 용건. 제목은 용건과 상대가 할 일을 드러낸다 | AR 25-50 제목줄 규칙 [G3], HBR 제목 키워드(ACTION, INFO, REQUEST) [G4], GitLab 「one email per subject」 [G7] |
| 배경은 결론 뒤에, 상대가 판단에 쓸 때만 쓴다 | HBR 「The reader doesn't necessarily want to know all the background」 [G4] |

## 3. 판정 질문 (문장마다)

| # | 질문 | 「예」면 | 근거 |
|---|---|---|---|
| Q1 | 이 문장을 빼면 상대의 행동·판단·이해가 달라지는가? | **남긴다**(아래는 건너뜀) | 「Do you need it? Does it provide value?」 [G1], 「remove words that don't add substance」 [G5] |
| Q2 | 상대가 이미 아는 내용인가? 상대가 쓴 말을 되풀이하거나, 상대가 알려 준 사실을 다시 확인하는 문장 | 뺄 후보 | 「Omit information that the audience doesn't need to know」 [G1], 국립국어원: 「잘 알고 계실 것입니다」는 군더더기 [K3], 토스 「이미 알고 있는 정보는 과감하게 생략」 [K5] |
| Q3 | 이 메일 안에서 이미 한 말인가? | 뺄 후보 | 「Do not repeat yourself」 [G2], 겹말 [G1], 「중복되는 내용은 삭제하고 간결하게」 [K3], 토스 Remove empty sentences [K5] |
| Q4 | 상대가 묻지 않은 정보나, 이번 용건 밖의 추가 요청인가? | 뺄 후보 | 「nothing more」 [G2], 「정보의 양을 적절하게 제시하였는가」 [K3] |
| Q5 | 판단을 바꾸지 않는 평가·감정·강조인가? (칭찬, 감탄, 「정말」, 「매우」, 「전반적으로 만족」) | 뺄 후보 | 「emotionless – adjectives can be subjective」, 「friendliness can lead to a lack of precision and unnecessary words」 [G2], 「Cut excess modifiers」 [G1] |
| Q6 | 누구나 쓰는 기성 문구인가? (「~드리고자 합니다」, 「바로 확인하겠습니다」, 맺음말 덧붙이기) | 뺄 후보 | Orwell: 기성 문구는 「construct your sentences for you – even think your thoughts for you」 [G8] |

국립국어원은 군더더기를 「빼도 문장을 이해하는 데 문제가 없는」 말로 설명한다 [K3]. Q2~Q6은 그 「문제가 없는」 경우를 유형으로 나눈 것이다.

## 4. 무게 달기와 빼면 안 되는 것

뺄 후보라고 바로 빼지 않는다.

- **뺀다:** 그 문장 때문에 결론·요청이 뒤로 밀리거나 묻힌다. 글이 한 화면을 넘는다. 같은 말이 되풀이된다.
- **줄이거나 합친다:** 한 구절로 줄여도 기능이 남는다.
- **남긴다:** 아래 「빼면 안 되는 것」에 걸린다.

빼면 안 되는 것:

- **상대에게 없는 맥락과 근거.** 상대가 우리 판단을 검증하는 데 필요한 사실이다. 「Use low-context communications by being explicit」 [G7]. 예를 들어 「포함된다고 봅니다」라고 답할 때, 무엇이 포함되는지를 한 문장으로 적어야 상대가 확인할 수 있다.
- **상대 질문에 대한 답.** 질문 수와 답 수를 맞춘다. 다만 「있으면 알려 달라」 같은 질문은 답하지 않으면 「없음」이 된다.
- **누가, 무엇을, 언제, 조건.** BLUF는 5W에 답한다 [G4]. 「가능하면 빨리」 대신 날짜를, 「많은」 대신 숫자를 쓴다 [K6]. 날짜가 없으면 재촉 문장은 Q5에 해당한다.
- **정중함의 최소선.** 인사, 호칭, 감사 한 번. 「brisk, but not terse」, 「remain human」 [G2], 「avoid sounding abrupt or unfriendly」 [G5]. Orwell의 여섯째 규칙은 규칙을 지키다 글이 거칠어지느니 규칙을 깨라고 한다 [G8].
- **사용자 본인의 말투.** 어미나 완곡 표현 같은 습관은 군더더기가 아니다.

## 5. 말 고르기

- **상대가 쓰는 말로.** 「Use the language that users … use themselves」 [G2]. 상대가 정한 용어가 있으면 그 용어로 답한다. 상대 분야의 전문어(법률, 특허, 회계 등)는 상대에게는 쉬운 말이다.
- **같은 것은 같은 말로.** 같은 대상을 다른 말로 바꿔 부르면 다른 것으로 읽힌다. 모호한 말은 쓰지 않는다. [G1 Consistency counts], [G6 Use terms consistently], [G7 ubiquitous language]
- **내부 용어는 밖으로 내보내지 않는다.** 내가 익숙한 말은 상대에게 「File not found」다(지식의 저주, curse of knowledge) [G6]. 사내 약어, 코드명, 티켓 번호, 상태 코드를 외부 메일에 그대로 쓰지 않는다. 꼭 써야 하면 처음 나올 때 풀어 쓴다. [G2], [K1 행정업무규정 제7조 ②]
- **인상을 주려는 말 대신 쉬운 말.** 「Jargon is complicated language used to impress, rather than to inform」 [G1]. 영어권에서는 leverage, synergy, getting alignment 같은 말을 쉬운 말로 바꾼다 [G7]. 한국어에서 같은 역할을 하는 말은 「고도화」, 「최적화」, 「제고」, 「제반」 같은 말이다. 대상과 결과를 쓴다.
- **문제를 좋게 포장하지 않는다.** 「Inefficient things shouldn't sound positive」 [G7].

## 6. 한국어 업무 메일에 옮길 때

### 6-1. 법과 공공 기준

- 국어기본법 제14조: 공문서는 「일반 국민이 알기 쉬운 용어와 문장으로」 쓴다 [K1].
- 행정업무규정 제7조 ②: 「간결하고 명확하게 표현하고 일반화되지 않은 약어와 전문용어 등의 사용을 피하여」 쓴다 [K1].
- 국립국어원 공공언어 진단 기준 [K3]
  - 정확성: 표기, 어휘 선택, 문법
  - 소통성 — 공공성: 고압적·권위적 표현을 삼갔는가
  - 소통성 — 정보성: 정보의 양과 배열이 적절한가
  - 소통성 — 용이성: 문장 길이가 적절한가, 쉽고 친숙한 용어와 어조인가

업무 메일은 공문서가 아니지만, 「상대가 한 번에 알아듣는 글」이라는 목적이 같아서 이 기준을 그대로 쓸 수 있다.

### 6-2. 쉬운 말과 다듬은 말

행정안전부 「행정업무운영 편람」 [K2]과 국립국어원 [K3, K4]의 예:

| 바꿀 말 | 쓸 말 |
|---|---|
| 득하여 | 받아 |
| 제고하다 | 높이다 |
| 제반 | 여러 |
| 차기, 차년도 | 다음, 다음 해 |
| 존치하다 | 그대로 두다 |
| 브로슈어 | 안내서 |
| 지자체(처음부터 줄임말) | 지방자치단체(이하 지자체) |
| R&D 과제 | 연구 개발(R&D) 과제 |

- 줄임말·외국 글자는 처음에 풀어 쓰고 괄호에 원어를 적는다 [K2].
- 지나친 명사화와 번역투, 피동을 피한다(「~에 대해」, 「~되어지다」) [K2, K3].
- 국립국어원 「다듬은 말」은 전문가 논의와 국민 수용도 조사를 거쳐 정한다 [K4]. 어떤 말로 바꿀지 헷갈리면 이것을 기준으로 삼는다.
- 다만 상대 분야에서 굳은 전문어는 상대의 말이므로 바꾸지 않는다(5절 첫째 항목).

### 6-3. 정중함은 위계에 맞춘다

- 편람은 대국민 문서에서 「~바람」, 「~할 것」 대신 「~하기 바랍니다」, 「~해 주시기 바랍니다」를 쓰라고 한다 [K2]. 기관이 국민에게 쓸 때의 기준이다.
- 같은 「~해 주시기 바랍니다」도 **윗사람에게는 지시처럼 읽힐 수 있다.** 상사에게는 안을 먼저 내고 확인을 구하는 꼴이 맞다(「~로 하려고 합니다. 의견 있으시면 말씀 부탁드립니다」).
- 영어권 가이드는 지시문에서 please를 빼라고 한다 [G2, G6]. 이것은 영어 지시문의 규칙이다. 한국어 업무 메일의 「부탁드립니다」까지 빼라는 뜻으로 옮기지 않는다.
- 문맥에 필요 없는 인적 정보(나이, 성별, 연락처 등)는 넣지 않는다 [K2].

### 6-4. 국내 기업 라이팅 원칙

- **토스** [K5]는 군더더기를 세 층으로 나눠 뺀다.
  - Weed cutting: 문장 안의 의미 없는 단어
  - Remove empty sentences: 의미 없는 문장, 같은 말 되풀이, 허전해 보여서 덧붙인 설명
  - Focus on key message: 상대가 이미 아는 정보. 「사용자가 이미 알고 있는 정보는 과감하게 생략」하고, 「모든 맥락을 설명해주는 것만 친절한 게 아니라, 때로는 정보를 생략해서 필요한 내용만 알려주는 것이 더 친절한 커뮤니케이션」이다.
  - 토스는 「단순히 글자 수를 줄이는 것보다 의미 없는 단어와 문장을 제거하는 것이 중요」하다고 밝힌다. 이 파일의 기준도 분량이 아니라 필요다.
  - 「Universal words」: 연령·교육 수준·업계에 따라 이해도가 다른 말, 유행어, 은어를 피한다.
  - 원칙(principle)은 방향만 주고 문장 하나하나의 옳고 그름을 가르지는 못한다고 토스는 설명한다. 그래서 구체적인 결정은 가이드라인으로 따로 정한다. ai-echo에서는 이 파일이 원칙이고, 사용자 피드백으로 쌓는 가드레일이 가이드라인이다(SKILL.md 14장).
- **카카오디벨로퍼스** [K6] 문서 작성 가이드
  - 두괄식으로 쓰고, 제목을 본문에서 되풀이하지 않는다.
  - 불확실한 표현(많은, 적은, 대량) 대신 숫자를 쓴다.
  - 한 용어에는 한 개념만. 약어는 처음에 괄호로 풀고, 이후 같은 용어를 쓴다.
  - 불필요한 수식어를 쓰지 않는다.
- **Microsoft 한국어 스타일 가이드** [K7]
  - 「clear, friendly and concise」, 「avoids an unnecessarily formal tone」
  - 영어를 한 단어씩 옮긴 번역투를 피한다.

## 7. 다 쓴 뒤 점검

- 한 번 빠르게 읽어 이해되는가 — 「understood by the reader in a single rapid reading」 [G3]
- 한 화면에 들어오는가 — 「fit all content in one pane」 [G4]
- 문장 하나에 생각 하나인가 [G6]. 한 문장에 정보가 여럿이면 나눈다 [K3].
- 상대 질문 수와 답 수가 맞는가
- AI로 쓴 초안이면 장황함과 되풀이를 다듬고, 보내는 사람이 이해하고 책임질 수 있는 문장만 남긴다 — 「AI tools can generate verbose and repetitive content. Edit for brevity」, 「Own your output」 [G7]

## 8. 예시

상황: 외주 디자인 업체가 시안을 보내며 다음 세 가지를 물었다.
1. 메인 화면 구성이 의도에 맞는지
2. 색상 A·B·C 중 무엇으로 할지
3. 수정할 곳이 있으면 금요일까지 알려 달라

**고치기 전**

> 안녕하세요, 박 실장님. 김민수입니다.
> 보내주신 시안을 팀 내부에서 꼼꼼히 검토했습니다. 전반적으로 아주 만족스럽습니다.
> 1. 메인 화면: 상단에 검색, 하단에 추천 목록을 둔 구성이 저희가 의도한 사용 흐름과 잘 맞습니다. 이대로 진행 부탁드립니다. 아이콘을 둥글게 바꾸신 것도 좋습니다.
> 2. 색상: 세 가지 모두 좋았지만 논의 끝에 B안으로 정했습니다. B안으로 진행 부탁드립니다.
> 3. 수정: 로그인 버튼 문구만 「로그인」으로 바꿔 주세요.
> 다음 달 오픈 일정이 빠듯하니 가능하면 빨리 작업 부탁드립니다. 최종본 주시면 바로 확인하겠습니다.
> 감사합니다. 좋은 하루 보내세요.

**고친 뒤**

> 안녕하세요, 박 실장님. 김민수입니다.
> 시안 검토했습니다. 아래 한 곳만 고쳐 B안으로 진행 부탁드립니다.
> 1. 메인 화면: 의도한 흐름과 맞습니다.
> 2. 색상: B안으로 정했습니다.
> 3. 수정: 로그인 버튼 문구를 「로그인」으로 바꿔 주세요.
> 감사합니다.

**뺀 문장**

- 팀 내부에서 꼼꼼히 검토했습니다 — 검토 방법은 상대가 쓸 데가 없다(Q4)
- 전반적으로 아주 만족스럽습니다 — 판단을 바꾸지 않는 평가(Q5)
- 상단에 검색, 하단에 추천 목록을 둔 구성이 — 상대가 만든 것을 되풀이(Q2)
- 이대로 진행 부탁드립니다(1번, 2번) — 첫 문단에 한 번만(Q3)
- 아이콘을 둥글게 바꾸신 것도 좋습니다 — 묻지 않은 칭찬(Q5)
- 세 가지 모두 좋았지만 논의 끝에 — 결론을 바꾸지 않는 경위(Q4)
- 가능하면 빨리 작업 부탁드립니다 — 날짜 없는 재촉이라 상대 행동이 달라지지 않는다(Q5). 실제 기한이 있으면 날짜로 남긴다
- 최종본 주시면 바로 확인하겠습니다, 좋은 하루 보내세요 — 기성 문구(Q6)

남긴 것: 인사와 이름, 질문 세 개에 대한 답, 감사 한 번. 모두 「빼면 안 되는 것」이다.

## 출처

| 식별자 | 출처 |
|---|---|
| G1 | U.S. General Services Administration, Federal Plain Language Guidelines — https://digital.gov/guides/plain-language/ (Avoid unnecessary words, Cut excess modifiers, Avoid doublets, Consistency counts, Avoid jargon) |
| G2 | GOV.UK, Writing to GOV.UK standards — https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/ (meet user needs, clear language, clear structure, right tone), A to Z style guide (Words to avoid, please) |
| G3 | U.S. Army, AR 25-50 Preparing and Managing Correspondence, 1-36·1-37 「The Army Writing Style」, 2-3 제목줄·본문 |
| G4 | Kabir Sehgal, 「How to Write Email with Military Precision」, Harvard Business Review, 2016-11-22 — https://hbr.org/2016/11/how-to-write-email-with-military-precision |
| G5 | Microsoft Writing Style Guide — https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice , https://learn.microsoft.com/en-us/style-guide/word-choice/use-simple-words-concise-sentences |
| G6 | Google Technical Writing One (short sentences, words, audience — curse of knowledge) https://developers.google.com/tech-writing/one , Google developer documentation style guide (tone, politeness) https://developers.google.com/style/tone |
| G7 | GitLab Handbook, Communication — https://handbook.gitlab.com/handbook/communication/ (Top tips, Email, Simple language, Ubiquitous language, Communicating when using generative AI tools) |
| G8 | George Orwell, 「Politics and the English Language」(1946) — https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/politics-and-the-english-language/ |
| K1 | 국어기본법 제14조·제17조, 행정업무의 운영 및 혁신에 관한 규정 제7조 — 국가법령정보센터 https://www.law.go.kr |
| K2 | 행정안전부, 「2025 행정업무운영 편람」 제2장 제1절 문서 작성의 일반원칙, 공공언어 바로 쓰기 |
| K3 | 국립국어원, 『개정판 한눈에 알아보는 공공언어 바로 쓰기』(2022) — https://www.korean.go.kr/front/etcData/etcDataView.do?mn_id=&etc_seq=699 |
| K4 | 문화체육관광부·국립국어원, 「2024년 다듬은 말」 보도자료(2025-02-10), 국립국어원 「우리말 다듬기」 |
| K5 | 토스, 「토스의 8가지 라이팅 원칙들」 — https://toss.tech/article/8-writing-principles-of-toss |
| K6 | 카카오디벨로퍼스, 내용 작성 가이드·스타일 가이드 — https://developers.kakao.com |
| K7 | Microsoft, Korean Localization Style Guide (download.microsoft.com) |
