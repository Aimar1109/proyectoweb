from .models import Membresia


def grupo_activo(request):
    if not request.user.is_authenticated:
        return {}
    grupo_id = request.session.get("grupo_activo_id")
    if not grupo_id:
        return {}
    membresia = (
        Membresia.objects
        .filter(usuario=request.user, grupo_id=grupo_id)
        .select_related("grupo")
        .first()
    )
    if membresia is None:
        request.session.pop("grupo_activo_id", None)
        return {}
    return {"grupo_activo": membresia.grupo, "membresia_activa": membresia}