from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.core.mail import send_mail
from django.http import FileResponse
from .models import Donation
from trees.models import Tree, Location
from .certificate import generate_certificate_pdf


# Public donation form
@require_http_methods(["GET", "POST"])
def donate_trees(request):
    """
    Public form where anyone can donate trees.
    Validates form and redirects to payment confirmation.
    Donation is NOT saved until payment is confirmed.
    """
    if request.method == 'POST':
        donor_name = request.POST.get('donor_name')
        donor_email = request.POST.get('donor_email')
        donor_phone = request.POST.get('donor_phone')
        number_of_trees = request.POST.get('number_of_trees')
        tree_type = request.POST.get('tree_type')
        location_id = request.POST.get('location')
        message = request.POST.get('message')
        
        try:
            # Validate number of trees
            num_trees = int(number_of_trees)
            if num_trees < 1:
                messages.error(request, 'Number of trees must be at least 1!')
                return redirect('donations:donate_trees')
            
            # Store form data in session (do NOT save to database yet)
            request.session['donation_data'] = {
                'donor_name': donor_name,
                'donor_email': donor_email,
                'donor_phone': donor_phone,
                'number_of_trees': num_trees,
                'tree_type': tree_type,
                'location_id': location_id,
                'message': message,
            }
            
            # Redirect to payment confirmation page
            return redirect('donations:payment_confirmation')
        
        except Exception as e:
            messages.error(request, f'Error processing donation: {str(e)}')
            return redirect('donations:donate_trees')
    
    # GET request - show form
    locations = Location.objects.all()
    context = {
        'locations': locations,
    }
    return render(request, 'donations/donate_trees.html', context)


# Payment confirmation page
@require_http_methods(["GET", "POST"])
def payment_confirmation(request):
    """
    Payment confirmation page.
    GET: Shows payment summary from session data
    POST: Saves donation to database after payment confirmed
    """
    # Get donation data from session
    donation_data = request.session.get('donation_data')
    
    if not donation_data:
        messages.error(request, 'No donation data found. Please start again.')
        return redirect('donations:donate_trees')
    
    if request.method == 'POST':
        # User confirmed payment - now save to database
        try:
            donation = Donation.objects.create(
                donor_name=donation_data['donor_name'],
                donor_email=donation_data['donor_email'],
                donor_phone=donation_data['donor_phone'],
                number_of_trees=donation_data['number_of_trees'],
                tree_type=donation_data['tree_type'],
                location_id=donation_data['location_id'],
                message=donation_data['message'],
                status='pending'  # Admin will approve
            )
            
            # Clear session data
            del request.session['donation_data']
            
            messages.success(
                request,
                f'Thank you, {donation_data["donor_name"]}! Your donation of {donation_data["number_of_trees"]} {donation_data["tree_type"]} trees has been confirmed and saved.'
            )
            return redirect('donations:donation_success', pk=donation.pk)
        
        except Exception as e:
            messages.error(request, f'Error saving donation: {str(e)}')
            return redirect('donations:payment_confirmation')
    
    # GET request - show payment confirmation page
    location = Location.objects.get(id=donation_data['location_id']) if donation_data.get('location_id') else None
    
    context = {
        'donation_data': donation_data,
        'location': location,
    }
    return render(request, 'donations/payment_confirmation.html', context)


# Donation success page
def donation_success(request, pk):
    """
    Show confirmation after donation.
    """
    donation = Donation.objects.get(pk=pk)
    context = {
        'donation': donation,
    }
    return render(request, 'donations/donation_success.html', context)


# View all donations (admin only)
def donation_list(request):
    """
    List all donations.
    Can be public or admin-only depending on requirements.
    """
    donations = Donation.objects.all()
    
    # Filter by status if provided
    status = request.GET.get('status')
    if status:
        donations = donations.filter(status=status)
    
    context = {
        'donations': donations,
        'statuses': Donation.STATUS_CHOICES,
    }
    return render(request, 'donations/donation_list.html', context)


# Download certificate PDF
def download_certificate(request, pk):
    """
    Generate and download certificate PDF for a donation.
    
    GET: Returns PDF file for download
    """
    # Get donation object or return 404
    donation = get_object_or_404(Donation, pk=pk)
    
    try:
        # Generate PDF
        pdf_buffer = generate_certificate_pdf(donation)
        
        # Create file response
        filename = f"Certificate_of_Plantation_{donation.donor_name.replace(' ', '_')}_{donation.id}.pdf"
        
        response = FileResponse(
            pdf_buffer,
            content_type='application/pdf'
        )
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        
        return response
    
    except Exception as e:
        messages.error(request, f'Error generating certificate: {str(e)}')
        return redirect('donations:donation_success', pk=pk)

