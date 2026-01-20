from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .earthquake_service import EarthquakeService


def index(request):
    """Render the main dashboard page"""
    return render(request, 'alerts/index.html')


@require_http_methods(["GET"])
def get_earthquake_data(request):
    """
    API endpoint to fetch and analyze earthquake data

    Query parameters:
        - days: Number of days to look back (default: 7)
        - min_magnitude: Minimum magnitude filter (default: 2.5)
        - k: Anomaly sensitivity factor (default: 1.5)
    """
    try:
        days = int(request.GET.get('days', 7))
        min_magnitude = float(request.GET.get('min_magnitude', 2.5))
        k = float(request.GET.get('k', 1.5))

        # Validate parameters
        if days < 1 or days > 365:
            return JsonResponse({'error': 'Days must be between 1 and 365'}, status=400)
        if min_magnitude < 0 or min_magnitude > 10:
            return JsonResponse({'error': 'Minimum magnitude must be between 0 and 10'}, status=400)
        if k < 0.1 or k > 10:
            return JsonResponse({'error': 'Sensitivity (k) must be between 0.1 and 10'}, status=400)

        # Fetch and analyze data
        data = EarthquakeService.get_analyzed_data(days, min_magnitude, k)

        # Format dates for JSON serialization
        for eq in data['earthquakes']:
            eq['time'] = eq['time'].isoformat()

        # Note: anomalies reference the same objects as earthquakes,
        # so their times are already converted

        return JsonResponse(data)

    except ValueError as e:
        return JsonResponse({'error': f'Invalid parameter: {str(e)}'}, status=400)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return JsonResponse({'error': f'Server error: {str(e)}'}, status=500)
