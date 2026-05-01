def check_escalation(intent):
    # 负面意图自动升级人工客服
    if intent == "complaint":
        return True
    return False