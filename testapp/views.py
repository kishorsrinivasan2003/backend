from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from datetime import datetime, timedelta

from .models import Alert
from .serializers import AlertSerializer

# Custom rate limiter storage

request_history = {}


THRESHOLD = 100

# POST /api/telemetry

@api_view(["POST"])
def testapp(request):

    data = request.data

    device_id = data["device_id"]
    metric = data["metric"]
    value = data["value"]


    current_time = datetime.now()

    # -------- Rate Limiter --------

    if device_id not in request_history:

        request_history[device_id] = []


    request_history[device_id] = [

        t for t in request_history[device_id]

        if current_time - t < timedelta(seconds=10)

    ]


    if len(request_history[device_id]) >= 3:

        return Response(
            {
                "error":"Too Many Requests"
            },
            status=429
        )


    request_history[device_id].append(current_time)

    if metric == "temperature" and value > THRESHOLD:


        Alert.objects.create(

            device_id=device_id,
            metric=metric,
            value=value,
            message="Temperature exceeded threshold"

        )

    return Response(
        {
            "status":"accepted"
        }
    )

# GET /api/alerts


@api_view(["GET"])
def alerts(request):

    data = Alert.objects.all()

    serializer = AlertSerializer(data, many=True)


    return Response(serializer.data)

# DELETE /api/alerts/id


@api_view(["DELETE"])
def delete_alert(request,id):

    try:

        alert = Alert.objects.get(id=id)

        alert.delete()


        return Response(
            {
                "message":"Deleted"
            }
        )


    except Alert.DoesNotExist:


        return Response(
            {
                "error":"Not found"
            },
            status=404
        )