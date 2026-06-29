class SemanticDictionary:

    SYNONYMS = {

        "login": [
            "signin",
            "authenticate",
            "username",
            "password",
            "credential"
        ],

        "logout": [
            "signout",
            "logoff",
            "exit"
        ],

        "upload": [
            "file",
            "browse",
            "attachment",
            "document"
        ],

        "download": [
            "file",
            "document",
            "save"
        ],

        "alert": [
            "popup",
            "dialog",
            "message"
        ],

        "javascript": [
            "alert",
            "prompt",
            "confirm",
            "dialog"
        ],

        "confirm": [
            "dialog",
            "popup",
            "alert"
        ],

        "prompt": [
            "dialog",
            "popup",
            "alert"
        ],

        "checkbox": [
            "check",
            "tick",
            "selection"
        ],

        "dropdown": [
            "select",
            "option",
            "choice"
        ],

        "slider": [
            "range",
            "drag",
            "move"
        ],

        "drag": [
            "drop",
            "move",
            "dragdrop"
        ],

        "drop": [
            "drag",
            "dragdrop",
            "move"
        ],

        "hover": [
            "mouseover",
            "mouseenter",
            "mouse",
            "pointer",
            "details",
            "avatar"
        ],

        "mouse": [
            "hover",
            "mouseover",
            "mouseout",
            "mouseenter",
            "mouseleave",
            "pointer"
        ],

        "mouseout": [
            "mouseleave",
            "mouse",
            "leave",
            "exit"
        ],

        "details": [
            "information",
            "profile",
            "description",
            "tooltip"
        ],

        "avatar": [
            "profile",
            "user",
            "image"
        ],

        "button": [
            "submit",
            "save",
            "continue",
            "next"
        ],

        "table": [
            "grid",
            "row",
            "column"
        ],

        "notification": [
            "message",
            "toast",
            "alert"
        ],

        "footer": [
            "bottom",
            "copyright"
        ],

        "link": [
            "hyperlink",
            "url",
            "navigate"
        ],

        "form": [
            "input",
            "field",
            "entry"
        ],

        "input": [
            "textbox",
            "field",
            "text"
        ],

        "dynamic": [
            "loading",
            "content",
            "ajax"
        ],

        "loading": [
            "dynamic",
            "content"
        ],

        "content": [
            "dynamic",
            "loading"
        ],

        "infinite": [
            "scroll",
            "continuous"
        ],

        "scroll": [
            "infinite",
            "page"
        ],

        "geolocation": [
            "location",
            "gps",
            "coordinates"
        ],

        "location": [
            "geolocation",
            "gps",
            "coordinates"
        ]
         
         
    }

    @staticmethod
    def expand_keywords(
        keywords: set
    ):

        expanded = set(
            keywords
        )

        for keyword in keywords:

            keyword = keyword.lower()

            if (
                keyword
                in
                SemanticDictionary.SYNONYMS
            ):

                expanded.update(
                    SemanticDictionary.SYNONYMS[
                        keyword
                    ]
                )

        return expanded