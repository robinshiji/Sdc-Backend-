from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ContactInquiryCreateView,
    CourseEnquiryCreateView,
    BrochureRequestCreateView,
    PlacedStudentListView,
    TrainerListView,
    CourseViewSet,
    CareerListView,
    JobApplicationCreateView,
    EventListView,
    EventGalleryPhotoListView,
    EventRegistrationCreateView,
)

router = DefaultRouter()
router.register(r'courses', CourseViewSet, basename='course')

urlpatterns = [
    path('', include(router.urls)),
    path('contact/', ContactInquiryCreateView.as_view(), name='contact-inquiry'),
    path('enquiry/', CourseEnquiryCreateView.as_view(), name='course-enquiry'),
    path('brochure/', BrochureRequestCreateView.as_view(), name='brochure-request'),
    path('placements/', PlacedStudentListView.as_view(), name='placed-students-list'),
    path('trainers/', TrainerListView.as_view(), name='trainers-list'),
    path('careers/', CareerListView.as_view(), name='careers-list'),
    path('job-application/', JobApplicationCreateView.as_view(), name='job-application'),
    path('events/', EventListView.as_view(), name='events-list'),
    path('event-gallery/', EventGalleryPhotoListView.as_view(), name='event-gallery-list'),
    path('event-registrations/', EventRegistrationCreateView.as_view(), name='event-registration'),
]
