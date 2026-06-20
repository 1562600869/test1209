from storage import load_data, save_data


VALID_ROLES = ["船长", "大副", "轮机员", "服务员"]
VALID_LICENSES = ["有效", "过期"]


def validate_role(role):
    return role in VALID_ROLES


def validate_license(license_status):
    return license_status in VALID_LICENSES


def get_role_list():
    return VALID_ROLES


def get_license_list():
    return VALID_LICENSES


def add_crew(crew_id, name, role, license_status, phone):
    if not validate_role(role):
        return False, f"职务无效，只能是：{', '.join(VALID_ROLES)}"
    if not validate_license(license_status):
        return False, f"执照状态无效，只能是：{', '.join(VALID_LICENSES)}"

    data = load_data()
    for crew in data["crews"]:
        if crew["crew_id"] == crew_id:
            return False, f"船员ID {crew_id} 已存在"

    data["crews"].append({
        "crew_id": crew_id,
        "name": name,
        "role": role,
        "license": license_status,
        "phone": phone
    })
    save_data(data)
    return True, f"船员 {name}（{crew_id}）添加成功"


def get_crew(crew_id):
    data = load_data()
    for crew in data["crews"]:
        if crew["crew_id"] == crew_id:
            return crew
    return None


def list_crews():
    data = load_data()
    return data["crews"]
