from math import cos, lcm, pi, sin

import streamlit as st


st.set_page_config(
    page_title="눈으로 보는 분수",
    page_icon="🍰",
    layout="centered",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Jua&family=Noto+Sans+KR:wght@400;500;700&display=swap');
    html, body, [class*="css"] { font-family: 'Noto Sans KR', sans-serif; }
    .stApp { background: #fffaf1; }
    h1, h2, h3 { color: #293d33; }
    .hero {
        padding: 1.6rem 1.8rem; border-radius: 24px; margin-bottom: 1.2rem;
        background: linear-gradient(120deg, #fff0c7, #e5f4dd);
        border: 1px solid #f2e4c2;
    }
    .hero h1 { font-family: 'Jua', sans-serif; margin: 0; font-size: 2.5rem; }
    .hero p { color: #53665b; margin: .45rem 0 0; }
    .fraction-card {
        background: white; border: 1px solid #eee6d8; border-radius: 18px;
        padding: 1rem 1.2rem; text-align: center; margin: .5rem 0;
        box-shadow: 0 4px 14px rgba(48, 57, 42, .05);
    }
    .fraction {
        color: #293d33; font-size: 1.65rem; font-weight: 700;
        display: inline-flex; vertical-align: middle;
    }
    .fraction-visual {
        display: inline-flex; flex-direction: column; align-items: center;
        vertical-align: middle; line-height: 1.05; margin: 0 .12em;
        min-width: 1.25em;
    }
    .fraction-rule { width: 100%; border-top: 2px solid currentColor; margin: 2px 0; }
    .fraction-label .fraction-visual { font-size: 1rem; }
    .calculation {
        display: flex; flex-wrap: wrap; align-items: center; justify-content: center;
        gap: .45rem; color: #293d33; font-size: 1.25rem; font-weight: 700;
        margin: .8rem 0;
    }
    .quiz-option {
        min-height: 64px; display: flex; align-items: center; justify-content: center;
        background: white; border: 1px solid #eee6d8; border-radius: 14px;
        margin: .2rem 0; font-size: 1.2rem; color: #293d33;
    }
    .fraction-label { color: #718074; font-size: .9rem; margin-top: .2rem; }
    .cake-row {
        display: flex; flex-wrap: wrap; justify-content: center; gap: 10px;
        margin: .65rem auto; max-width: 430px;
    }
    .cake {
        width: 116px; height: 108px; overflow: visible;
        filter: drop-shadow(0 3px 2px rgba(100, 72, 30, .18));
    }
    .bar-caption { color: #7a8178; font-size: .82rem; text-align: center; }
    .tip {
        background: #edf5e9; border-radius: 14px; padding: .8rem 1rem;
        color: #405949; margin: .6rem 0 1rem;
    }
    .reward-card {
        background: linear-gradient(135deg, #fff0c7, #f8e5ee);
        border: 1px solid #f0dfc4; border-radius: 22px;
        margin: 1rem 0; padding: 1rem; text-align: center;
    }
    .hungry-bear {
        display: flex; align-items: center; gap: .8rem;
        background: #fff3d8; border: 1px solid #f0dfc4; border-radius: 16px;
        color: #684a2c; margin: .8rem 0 1.2rem; padding: .8rem 1rem;
    }
    .hungry-bear-icon { width: 64px; height: 64px; flex: 0 0 64px; }
    .reward-scene {
        height: 150px; position: relative; overflow: hidden;
        max-width: 320px; margin: 0 auto;
    }
    .reward-bear {
        position: absolute; left: calc(50% - 82px); top: 38px;
        font-size: 4.4rem; line-height: 1;
        animation: bear-munch .55s ease-in-out infinite alternate;
    }
    .reward-cake-bite {
        position: absolute; left: calc(50% + 30px); top: 72px;
        font-size: 2rem; line-height: 1;
        animation: cake-feed 1.5s ease-in-out infinite;
    }
    .reward-yum {
        position: absolute; left: calc(50% + 16px); top: 25px;
        color: #b45b00; font-weight: 700; transform: rotate(8deg);
    }
    @keyframes bear-munch {
        from { transform: rotate(-4deg) translateY(0); }
        to { transform: rotate(4deg) translateY(-4px); }
    }
    @keyframes cake-feed {
        0%, 12% { opacity: 1; transform: translate(0, 0) scale(1); }
        48%, 65% { opacity: 1; transform: translate(-48px, -12px) scale(.8); }
        82%, 92% { opacity: 0; transform: translate(-48px, -12px) scale(.1); }
        100% { opacity: 0; transform: translate(0, 0) scale(1); }
    }
    @media (prefers-reduced-motion: reduce) {
        .reward-bear, .reward-cake-bite { animation: none; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
      <h1>🍰 눈으로 보는 분수</h1>
      <p>분수를 직접 만들고, 더하고 빼고, 그림으로 확인해 봐요!</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="hungry-bear">'
    '<svg class="hungry-bear-icon" viewBox="0 0 72 72" role="img" aria-label="슬픈 표정의 곰">'
    '<circle cx="18" cy="20" r="13" fill="#8b5e3c"/><circle cx="18" cy="20" r="6" fill="#d79c7a"/>'
    '<circle cx="54" cy="20" r="13" fill="#8b5e3c"/><circle cx="54" cy="20" r="6" fill="#d79c7a"/>'
    '<circle cx="36" cy="38" r="27" fill="#a8734d"/>'
    '<path d="M23 29 Q27 25 32 28 M40 28 Q45 25 49 29" '
    'fill="none" stroke="#49352a" stroke-width="2.5" stroke-linecap="round"/>'
    '<circle cx="28" cy="35" r="2" fill="#30241e"/><circle cx="44" cy="35" r="2" fill="#30241e"/>'
    '<ellipse cx="36" cy="48" rx="14" ry="9" fill="#f0d7bc"/>'
    '<ellipse cx="36" cy="45" rx="3" ry="2" fill="#49352a"/>'
    '<path d="M30 52 Q36 46 42 52" fill="none" stroke="#49352a" stroke-width="2" stroke-linecap="round"/>'
    '<path d="M19 39 C16 43 17 47 20 47 C23 47 23 43 19 39Z" fill="#8bd3e6"/>'
    '</svg>'
    '<span><strong>곰이 배고파요!</strong> 퀴즈 5문제를 모두 맞히면 곰이 케이크를 먹을 수 있어요.</span>'
    '</div>',
    unsafe_allow_html=True,
)


def fraction_markup(numerator: int, denominator: int) -> str:
    return (
        '<span class="fraction-visual">'
        f'<span>{numerator}</span><span class="fraction-rule"></span>'
        f'<span>{denominator}</span></span>'
    )


def cake_svg(filled_slices: int, denominator: int) -> str:
    center_x = 50
    center_y = 34
    radius_x = 42
    radius_y = 28
    slice_paths = []
    side_cuts = []
    for index in range(denominator):
        start_angle = -pi / 2 + index * 2 * pi / denominator
        end_angle = -pi / 2 + (index + 1) * 2 * pi / denominator
        start_x = center_x + radius_x * cos(start_angle)
        start_y = center_y + radius_y * sin(start_angle)
        end_x = center_x + radius_x * cos(end_angle)
        end_y = center_y + radius_y * sin(end_angle)
        fill = "#ffc96b" if index < filled_slices else "#fff4d8"
        slice_paths.append(
            f'<path d="M {center_x} {center_y} L {start_x:.2f} {start_y:.2f} '
            f'A {radius_x} {radius_y} 0 0 1 {end_x:.2f} {end_y:.2f} Z" '
            f'fill="{fill}" stroke="#fffaf1" stroke-width="1.5" '
            'stroke-linejoin="round"/>'
        )
        if index and sin(start_angle) > 0:
            side_x = center_x + radius_x * cos(start_angle)
            side_y = center_y + radius_y * sin(start_angle)
            side_cuts.append(
                f'<path d="M {side_x:.2f} {side_y:.2f} L {side_x:.2f} {side_y + 14:.2f}" '
                'stroke="#a96336" stroke-width="1.2"/>'
            )

    toppings = ""
    if denominator <= 18:
        toppings = (
            '<g aria-hidden="true">'
            '<path d="M33 31 C29 31 29 36 32 40 C34 43 37 40 38 36 C39 33 36 30 33 31Z" '
            'fill="#e9574f" stroke="#b84238" stroke-width=".7"/>'
            '<path d="M31 32 Q33 29 35 32 Q37 29 39 32 Q36 34 31 32Z" fill="#5a9b59"/>'
            '<path d="M67 31 C63 31 63 36 66 40 C68 43 71 40 72 36 C73 33 70 30 67 31Z" '
            'fill="#e9574f" stroke="#b84238" stroke-width=".7"/>'
            '<path d="M65 32 Q67 29 69 32 Q71 29 73 32 Q70 34 65 32Z" fill="#5a9b59"/>'
            '<rect x="48" y="13" width="4" height="17" rx="1.5" '
            'fill="#fff7e6" stroke="#dfa84f" stroke-width=".8"/>'
            '<path d="M50 13 C45 10 48 5 50 3 C53 7 55 10 50 13Z" '
            'fill="#ff9f43" stroke="#e66f32" stroke-width=".7"/>'
            '<path d="M50 11 C48 9 50 7 51 6 C52 9 52 10 50 11Z" fill="#ffe17b"/>'
            '</g>'
        )

    return (
        f'<svg class="cake" viewBox="0 0 100 90" role="img" '
        f'aria-label="{filled_slices}조각 색칠, 전체 {denominator}조각">'
        '<ellipse cx="50" cy="69" rx="40" ry="10" fill="#e8d2aa"/>'
        '<path d="M8 34 A42 28 0 0 0 92 34 L92 48 '
        'A42 28 0 0 1 8 48 Z" fill="#d98d51" stroke="#b8743e" stroke-width="1"/>'
        '<path d="M9 51 Q50 69 91 51 L91 55 Q50 73 9 55 Z" '
        'fill="#fff0c1" stroke="#edc989" stroke-width=".7"/>'
        f'{"".join(slice_paths)}'
        f'{"".join(side_cuts)}'
        '<ellipse cx="50" cy="34" rx="42" ry="28" fill="none" '
        'stroke="#e5ad4f" stroke-width="1.5"/>'
        '<path d="M8 34 A42 28 0 0 0 92 34" fill="none" '
        'stroke="#fff2cf" stroke-width="3.5" stroke-linecap="round"/>'
        f'{toppings}'
        '</svg>'
    )


def fraction_card(numerator: int, denominator: int, label: str = "") -> None:
    """Show a fraction as equal cake slices, including whole cakes if needed."""
    whole_parts, remainder = divmod(numerator, denominator)
    units = whole_parts + (1 if remainder else 0)
    if numerator == 0:
        units = 1

    st.markdown(
        f'<div class="fraction-card"><div class="fraction">{fraction_markup(numerator, denominator)}</div>'
        f'<div class="fraction-label">{label}</div></div>',
        unsafe_allow_html=True,
    )
    cakes = []
    for unit in range(units):
        filled_in_unit = min(max(numerator - unit * denominator, 0), denominator)
        cakes.append(cake_svg(filled_in_unit, denominator))
    st.markdown(
        f'<div class="cake-row">{"".join(cakes)}</div>',
        unsafe_allow_html=True,
    )
    if numerator >= denominator:
        st.markdown(
            f'<div class="bar-caption">색칠된 케이크 조각 {numerator}개 · 한 케이크는 {denominator}조각</div>',
            unsafe_allow_html=True,
        )


def fraction_inputs(prefix: str, title: str) -> tuple[int, int]:
    st.subheader(title)
    left, right = st.columns(2)
    with left:
        denominator = st.slider(
            "분모 (전체 조각 수)",
            min_value=2,
            max_value=12,
            value=4,
            key=f"{prefix}_denominator",
        )
    with right:
        numerator = st.slider(
            "분자 (색칠한 조각 수)",
            min_value=0,
            max_value=denominator * 2,
            value=min(3, denominator * 2),
            key=f"{prefix}_numerator",
        )
    return numerator, denominator


tabs = st.tabs(
    ["🍰 분수 만들기", "➕➖ 더하고 빼기", "⚖️ 분수 비교하기", "🔎 같은 크기 찾기", "🎯 분수 퀴즈"]
)

with tabs[0]:
    st.markdown(
        '<div class="tip">먼저 분수가 얼마나 클지 생각해 보세요. '
        '분모는 한 판을 똑같이 나눈 조각 수, 분자는 색칠한 조각 수예요.</div>',
        unsafe_allow_html=True,
    )
    numerator, denominator = fraction_inputs("make", "분수를 직접 만들어 봐요")
    fraction_card(numerator, denominator, "색칠한 부분")
    if numerator < denominator:
        st.caption(f"한 판을 {denominator}조각으로 나누고, 그중 {numerator}조각을 색칠했어요.")
    elif numerator == denominator:
        st.caption(f"{numerator}조각 중 {denominator}조각을 색칠해 한 판 전체와 같아요!")
    else:
        st.caption(f"한 판을 모두 색칠하고, 다음 판에도 {numerator - denominator}조각을 색칠했어요.")

with tabs[1]:
    st.markdown(
        '<div class="tip">분모가 다르면 먼저 공통 분모로 바꿔요. '
        '그다음 분자끼리 더하거나 빼고, 분모는 그대로 써요.</div>',
        unsafe_allow_html=True,
    )
    operation = st.radio(
        "어떤 계산을 해 볼까요?",
        ["더하기 (+)", "빼기 (−)"],
        horizontal=True,
        key="arithmetic_operation",
    )
    first_col, second_col = st.columns(2)
    with first_col:
        first_denominator = st.slider(
            "첫 번째 분모",
            min_value=2,
            max_value=18,
            value=2,
            key="arithmetic_first_denominator",
        )
        st.markdown(
            '<h3>첫 번째 분수의 <strong style="color:#b45b00">분자</strong></h3>',
            unsafe_allow_html=True,
        )
        st.caption("색칠한 조각 수")
        first_numerator = st.selectbox(
            "첫 번째 분수의 분자",
            range(19),
            index=1,
            key="arithmetic_first_numerator_fixed",
            label_visibility="collapsed",
        )
    with second_col:
        second_denominator = st.slider(
            "두 번째 분모",
            min_value=2,
            max_value=18,
            value=3,
            key="arithmetic_second_denominator",
        )
        second_max = (
            18
            if operation == "더하기 (+)"
            else min(
                18,
                (first_numerator * second_denominator) // first_denominator,
            )
        )
        st.markdown(
            '<h3>두 번째 분수의 <strong style="color:#b45b00">분자</strong></h3>',
            unsafe_allow_html=True,
        )
        st.caption("색칠한 조각 수")
        second_numerator = st.selectbox(
            "두 번째 분수의 분자",
            range(second_max + 1),
            index=min(1, second_max),
            key=(
                "arithmetic_second_numerator_add_fixed"
                if operation == "더하기 (+)"
                else "arithmetic_second_numerator_subtract_fixed"
            ),
            label_visibility="collapsed",
        )

    common_denominator = lcm(first_denominator, second_denominator)
    first_common_numerator = first_numerator * (common_denominator // first_denominator)
    second_common_numerator = second_numerator * (common_denominator // second_denominator)
    result_numerator = (
        first_common_numerator + second_common_numerator
        if operation == "더하기 (+)"
        else first_common_numerator - second_common_numerator
    )
    operator = "+" if operation == "더하기 (+)" else "−"

    st.markdown(
        f'<p>공통 분모는 <strong>{common_denominator}</strong>예요. '
        f'{fraction_markup(first_numerator, first_denominator)} = '
        f'{fraction_markup(first_common_numerator, common_denominator)}, '
        f'{fraction_markup(second_numerator, second_denominator)} = '
        f'{fraction_markup(second_common_numerator, common_denominator)}로 바꿔요.</p>',
        unsafe_allow_html=True,
    )
    first, second, result = st.columns(3)
    with first:
        fraction_card(
            first_common_numerator,
            common_denominator,
            f"{fraction_markup(first_numerator, first_denominator)}을 공통 분모로 바꿨어요",
        )
    with second:
        fraction_card(
            second_common_numerator,
            common_denominator,
            f"{fraction_markup(second_numerator, second_denominator)}을 공통 분모로 바꿨어요",
        )
    with result:
        fraction_card(result_numerator, common_denominator, "계산 결과")

    st.markdown(
        '<div class="calculation">'
        f'{fraction_markup(first_common_numerator, common_denominator)}'
        f'<span>{operator}</span>'
        f'{fraction_markup(second_common_numerator, common_denominator)}'
        '<span>=</span>'
        f'{fraction_markup(result_numerator, common_denominator)}'
        '</div>',
        unsafe_allow_html=True,
    )
    st.caption(
        f"공통 분모를 {common_denominator}로 맞춘 뒤, "
        f"분자만 {first_common_numerator} {operator} "
        f"{second_common_numerator} = {result_numerator}로 계산했어요."
    )

with tabs[2]:
    st.markdown(
        '<div class="tip">두 그림을 보기 전에 어떤 분수가 더 클지 먼저 예상해 보세요. '
        '분모가 달라도 각 그림의 한 판 크기는 같아요.</div>',
        unsafe_allow_html=True,
    )
    left_col, right_col = st.columns(2)
    with left_col:
        left_n, left_d = fraction_inputs("compare_left", "첫 번째 분수")
    with right_col:
        right_n, right_d = fraction_inputs("compare_right", "두 번째 분수")

    prediction = st.radio(
        "어느 분수가 더 클까요?",
        ["첫 번째 분수", "두 번째 분수", "크기가 같아요"],
        horizontal=True,
        key="compare_prediction",
    )
    show_comparison = st.button("그림으로 확인하기", type="primary", key="show_comparison")

    first, second = st.columns(2)
    with first:
        fraction_card(left_n, left_d, "첫 번째 분수")
    with second:
        fraction_card(right_n, right_d, "두 번째 분수")

    if show_comparison:
        left_value = left_n / left_d
        right_value = right_n / right_d
        correct = (
            "첫 번째 분수" if left_value > right_value
            else "두 번째 분수" if right_value > left_value
            else "크기가 같아요"
        )
        st.success(f"정답은 **{correct}**이에요!")
        st.info(f"내 예상: {prediction} · 그림에서 색칠된 부분의 크기를 비교해 보세요.")

with tabs[3]:
    st.markdown(
        '<div class="tip">분자와 분모에 같은 수를 곱하면 그림의 조각 수는 달라져도 '
        '색칠된 전체 크기는 그대로예요.</div>',
        unsafe_allow_html=True,
    )
    base_n, base_d = fraction_inputs("equivalent", "기준 분수를 골라요")
    multiplier = st.selectbox("분자와 분모에 곱할 수", [2, 3, 4, 5], index=0)
    same_n, same_d = base_n * multiplier, base_d * multiplier

    first, second = st.columns(2)
    with first:
        fraction_card(base_n, base_d, "기준 분수")
    with second:
        fraction_card(same_n, same_d, f"{base_n}와 {base_d}에 각각 {multiplier}를 곱했어요")
    st.markdown(
        '<div class="calculation">'
        f'<span>따라서</span>{fraction_markup(base_n, base_d)}<span>=</span>'
        f'{fraction_markup(same_n, same_d)}<span>예요!</span>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.caption("두 그림의 색칠된 크기를 비교해 보세요.")

QUIZ_QUESTIONS = [
    {
        "question": (
            "같은 크기의 조각으로 나눈 피자에서 "
            f"{fraction_markup(2, 6)} + {fraction_markup(3, 6)}은 얼마일까요?"
        ),
        "options": [(1, 6), (5, 6), (5, 12), (6, 5)],
        "answer": (5, 6),
        "explanation": "분모는 그대로 두고 분자끼리 더해요. 2 더하기 3은 5예요.",
    },
    {
        "question": f"{fraction_markup(4, 7)} − {fraction_markup(2, 7)}은 얼마일까요?",
        "options": [(2, 7), (2, 14), (6, 7), (2, 5)],
        "answer": (2, 7),
        "explanation": "분모는 그대로 두고 분자끼리 빼요. 4 빼기 2는 2예요.",
    },
    {
        "question": f"{fraction_markup(1, 2)}과 크기가 같은 분수는 무엇일까요?",
        "options": [(2, 3), (2, 4), (3, 4), (1, 4)],
        "answer": (2, 4),
        "explanation": "분자와 분모에 각각 2를 곱해도 분수의 크기는 같아요.",
    },
    {
        "question": "어느 분수가 더 클까요?",
        "options": [(3, 8), (5, 8), "같아요", "알 수 없어요"],
        "answer": (5, 8),
        "explanation": "분모가 같으면 분자가 큰 분수가 더 커요.",
    },
    {
        "question": (
            f"{fraction_markup(1, 2)} + {fraction_markup(1, 3)}은 얼마일까요?"
        ),
        "options": [(1, 5), (2, 5), (5, 6), (2, 6)],
        "answer": (5, 6),
        "explanation": "분모를 6으로 맞추면 분자는 3과 2예요. 3 더하기 2는 5예요.",
    },
]

with tabs[4]:
    st.markdown(
        '<div class="tip">배운 내용을 퀴즈로 확인해 봐요. 답을 고른 뒤 확인 버튼을 눌러 주세요!</div>',
        unsafe_allow_html=True,
    )
    if st.session_state.get("quiz_question_count") != len(QUIZ_QUESTIONS):
        st.session_state.quiz_index = 0
        st.session_state.quiz_score = 0
        st.session_state.quiz_answered = False
        st.session_state.quiz_reward_played = False
        st.session_state.quiz_question_count = len(QUIZ_QUESTIONS)
    elif "quiz_reward_played" not in st.session_state:
        st.session_state.quiz_reward_played = False

    if st.session_state.quiz_index >= len(QUIZ_QUESTIONS):
        st.header("퀴즈 끝!")
        st.write(
            f"모두 풀었어요. 전체 {len(QUIZ_QUESTIONS)}문제 중 "
            f"{st.session_state.quiz_score}문제를 맞혔어요!"
        )
        if st.session_state.quiz_score == len(QUIZ_QUESTIONS):
            st.markdown(
                '<div class="reward-card">'
                '<h3>만점 축하해요!</h3>'
                '<div class="reward-scene" role="img" aria-label="곰 캐릭터가 케이크를 먹어요">'
                '<span class="reward-bear" aria-hidden="true">🐻</span>'
                '<span class="reward-cake-bite" aria-hidden="true">🍰</span>'
                '<span class="reward-yum" aria-hidden="true">냠!</span>'
                '</div>'
                '<p>분수 퀴즈를 모두 맞혀서 곰이 케이크를 먹고 있어요!</p>'
                '</div>',
                unsafe_allow_html=True,
            )
            if not st.session_state.quiz_reward_played:
                st.session_state.quiz_reward_played = True
                st.balloons()
        else:
            st.info("다시 도전해서 곰에게 케이크를 선물해 보세요!")
        if st.button("처음부터 다시 풀기", type="primary"):
            st.session_state.quiz_index = 0
            st.session_state.quiz_score = 0
            st.session_state.quiz_answered = False
            st.session_state.quiz_reward_played = False
            st.rerun()
    else:
        index = st.session_state.quiz_index
        question = QUIZ_QUESTIONS[index]
        st.progress(
            index / len(QUIZ_QUESTIONS),
            text=f"{index + 1}번째 문제 · 전체 {len(QUIZ_QUESTIONS)}문제",
        )
        st.markdown(
            f'<div class="calculation">{question["question"]}</div>',
            unsafe_allow_html=True,
        )
        answer_letters = ["A", "B", "C", "D"]
        for row_start in range(0, len(question["options"]), 2):
            option_columns = st.columns(2)
            for offset, option_column in enumerate(option_columns):
                option_index = row_start + offset
                if option_index >= len(question["options"]):
                    continue
                option = question["options"][option_index]
                option_display = (
                    fraction_markup(option[0], option[1])
                    if isinstance(option, tuple)
                    else option
                )
                with option_column:
                    st.markdown(
                        f'<div class="quiz-option"><strong>{answer_letters[option_index]}.</strong>'
                        f'&nbsp;{option_display}</div>',
                        unsafe_allow_html=True,
                    )
        selected_letter = st.radio(
            "정답을 골라요",
            answer_letters,
            key=f"quiz_answer_{index}",
            label_visibility="collapsed",
            format_func=lambda letter: f"{letter}번",
        )
        selected_answer = question["options"][answer_letters.index(selected_letter)]

        if not st.session_state.quiz_answered:
            if st.button("정답 확인", type="primary", key=f"check_quiz_{index}"):
                st.session_state.quiz_answered = True
                st.session_state.quiz_was_correct = selected_answer == question["answer"]
                if st.session_state.quiz_was_correct:
                    st.session_state.quiz_score += 1
                st.rerun()
        else:
            if st.session_state.quiz_was_correct:
                st.success(f"정답이에요! {question['explanation']}")
            else:
                answer = question["answer"]
                correct_display = fraction_markup(answer[0], answer[1])
                st.markdown(
                    f'<div class="tip">아쉬워요. 정답은 {correct_display}예요. '
                    f'{question["explanation"]}</div>',
                    unsafe_allow_html=True,
                )
            if st.button("다음 문제", type="primary", key=f"next_quiz_{index}"):
                st.session_state.quiz_index += 1
                st.session_state.quiz_answered = False
                st.rerun()
        st.caption(f"현재 점수: {st.session_state.quiz_score}점")

st.divider()
st.caption("초등학교 4학년 수학 · 분수의 덧셈과 뺄셈")
