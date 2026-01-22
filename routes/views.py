from rest_framework.views import APIView
from rest_framework.response import Response
from routes.services import get_route, calculate_fuel_cost, get_optimal_fuel_stops

class RouteAPI(APIView):
    def post(self, request):
        start = request.data.get("start")
        end = request.data.get("end")

        if not start or not end:
            return Response({"error": "start and end are required"}, status=400)

        route_data = get_route(start, end)
        fuel_info = calculate_fuel_cost(route_data)
        fuel_stops = get_optimal_fuel_stops(route_data)

        return Response({
            "route": route_data,
            "fuel_info": fuel_info,
            "fuel_stops": fuel_stops
        })
