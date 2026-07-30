def execute(df, code):

    local_scope = {
        "df": df
    }

    exec(code, {}, local_scope)

    return local_scope["answer"]