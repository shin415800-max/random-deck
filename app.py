        "📥 추첨 결과 다운로드 (.txt)",
        data=result_text,
        file_name="limbus_random_deck.txt",
        mime="text/plain",
        use_container_width=True,
    )
    st.text_area("결과 텍스트 (복사 가능)", value=result_text, height=150)
else:
    st.info("아직 추첨 결과가 없습니다. 왼쪽에서 키워드와 인원수를 선택한 뒤 '랜덤 덱 생성'을 눌러 주세요.")

with st.expander("등록된 인격 목록 확인"):
    for sinner in st.session_state.identity_data:
        with st.container(border=True):
            st.markdown(f"**{sinner['sinner']}**")
            for keyword in all_keywords:
                names = [
                    normalize_identity(item)
                    for item in sinner.get(keyword, [])
                ]
                names = [item for item in names if item]
                if names:
                    st.write(f"- **{keyword}:** " + ", ".join(
                        item["name"] + (f" ({item['rarity']})" if item["rarity"] else "")
                        for item in names
                    ))

st.caption(
    f"현재 추첨 조건: {keyword_label}"
    + (f" / {'AND' if match_mode == 'AND' else 'OR'} 조건" if len(selected_keywords) == 2 else "")
)

st.caption(
    "※ 추가 키워드와 인격 등록 내용은 현재 브라우저 세션 동안 유지됩니다. "
    "앱을 새로 시작하면 초기화될 수 있습니다. "
    "초기 인격 데이터는 편집 가능한 참고용 초안이므로 실제 게임 내 분류를 확인해 주세요."
)
