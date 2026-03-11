
persona_map = {
    "U1":"NEW",
    "U2":"RETURNING",
    "U3":"POWER",
}
def get_persona(user_id: str):
    return persona_map.get(user_id,"RETURNING")
