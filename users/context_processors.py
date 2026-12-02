def navigation_context(request):
    """Передаёт в шаблоны сведения о ролевых правах пользователя."""
    user = request.user
    return {
        "is_request_manager": (
            user.is_authenticated
            and user.has_perm("user_requests.view_all_requests")
        ),
    }
