import plotly.express as px


# =====================================================
# LINE CHART
# =====================================================

def create_line_chart(
    df,
    x,
    y,
    title
):

    fig = px.line(

        df,

        x=x,
        y=y,

        markers=True,

        title=title

    )

    fig.update_traces(

        line=dict(
            width=4
        )

    )

    fig.update_layout(

        template="plotly_white",

        hovermode="x unified",

        paper_bgcolor="white",
        plot_bgcolor="white",

        margin=dict(

            l=20,
            r=20,
            t=60,
            b=20

        ),

        title=dict(

            x=0.03,

            font=dict(
                size=22
            )

        )

    )

    return fig


# =====================================================
# BAR CHART
# =====================================================

def create_bar_chart(
    df,
    x,
    y,
    title
):

    fig = px.bar(

        df,

        x=x,
        y=y,

        title=title

    )

    fig.update_layout(

        template="plotly_white",

        paper_bgcolor="white",
        plot_bgcolor="white",

        margin=dict(

            l=20,
            r=20,
            t=60,
            b=20

        )

    )

    return fig


# =====================================================
# PIE CHART
# =====================================================

def create_pie_chart(
    df,
    names,
    values,
    title
):

    fig = px.pie(

        df,

        names=names,
        values=values,

        hole=0.5,

        title=title

    )

    fig.update_layout(

        template="plotly_white",

        paper_bgcolor="white",

        margin=dict(

            l=20,
            r=20,
            t=60,
            b=20

        )

    )

    return fig