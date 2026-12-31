!> Module: tracker — Sliding-window anomaly tracker
module tracker_mod
  implicit none
  private

  public :: AnomalyTracker, tracker_create, tracker_free, tracker_feed, tracker_check

  !> Sliding-window tracker for anomaly detection
  type :: AnomalyTracker
    integer                       :: window_size  = 0
    integer                       :: count        = 0
    double precision, allocatable :: history(:)
    double precision              :: baseline_mean = 0.0d0
    double precision              :: baseline_std  = 0.0d0
    logical                       :: baseline_set  = .false.
  end type AnomalyTracker

contains

  function tracker_create(window_size) result(t)
    integer, intent(in)    :: window_size
    type(AnomalyTracker)   :: t
    t%window_size   = window_size
    t%count         = 0
    t%baseline_mean = 0.0d0
    t%baseline_std  = 0.0d0
    t%baseline_set  = .false.
    allocate(t%history(window_size))
    t%history = 0.0d0
  end function tracker_create

  subroutine tracker_free(t)
    type(AnomalyTracker), intent(inout) :: t
    if (allocated(t%history)) deallocate(t%history)
    t%count       = 0
    t%window_size = 0
  end subroutine tracker_free

  !> Feed an observation; returns 0=nominal, 1=warning, 2=critical
  function tracker_feed(t, observation) result(status)
    type(AnomalyTracker), intent(inout) :: t
    double precision,     intent(in)    :: observation
    integer :: status
    integer :: i
    double precision :: sum_val, var_val, d

    if (t%count < t%window_size) then
      t%count = t%count + 1
      t%history(t%count) = observation
    else
      ! Shift left
      do i = 1, t%window_size - 1
        t%history(i) = t%history(i + 1)
      end do
      t%history(t%window_size) = observation
    end if

    ! Establish baseline after filling window once
    if (t%count == t%window_size .and. .not. t%baseline_set) then
      sum_val = sum(t%history)
      t%baseline_mean = sum_val / dble(t%window_size)
      var_val = 0.0d0
      do i = 1, t%window_size
        d = t%history(i) - t%baseline_mean
        var_val = var_val + d * d
      end do
      t%baseline_std = sqrt(var_val / dble(t%window_size))
      t%baseline_set = .true.
      status = 0  ! just established baseline
      return
    end if

    status = tracker_check(t)
  end function tracker_feed

  !> Check current state: 0=nominal, 1=warning, 2=critical
  function tracker_check(t) result(status)
    type(AnomalyTracker), intent(in) :: t
    integer :: status
    double precision :: latest, zscore

    if (.not. t%baseline_set .or. t%count == 0) then
      status = 0
      return
    end if

    latest = t%history(t%count)
    if (t%baseline_std < 1.0d-15) then
      status = 0
      return
    end if

    zscore = abs(latest - t%baseline_mean) / t%baseline_std

    if (zscore > 3.0d0) then
      status = 2  ! critical
    else if (zscore > 2.0d0) then
      status = 1  ! warning
    else
      status = 0  ! nominal
    end if
  end function tracker_check

end module tracker_mod
