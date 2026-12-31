!> Test: Musical chord progression conservation analysis
program test_chords
  use conservation_spectral
  implicit none

  type(TensionGraph)        :: g
  type(ConservationReport)  :: rpt
  type(AnomalyTracker)      :: trk
  integer :: i, status, pass_count, fail_count
  double precision :: tolerance

  pass_count = 0
  fail_count = 0
  tolerance = 1.0d-10

  print '(a)', '=== Conservation Spectral SDK — Fortran Tests ==='
  print '(a)', ''

  ! --- Test 1: Graph construction ---
  print '(a)', 'Test 1: Graph construction... '
  g = tension_graph_create(7)
  if (g%n_vertices /= 7) then
    print '(a)', '  FAIL: n_vertices'
    fail_count = fail_count + 1
  else
    print '(a)', '  PASS: n_vertices = 7'
    pass_count = pass_count + 1
  end if

  ! C major scale: C=0 D=2 E=4 F=5 G=7 A=9 B=11 (MIDI note numbers mod 12)
  call g%add_vertex(0, 0.0d0)   ! C
  call g%add_vertex(1, 2.0d0)   ! D
  call g%add_vertex(2, 4.0d0)   ! E
  call g%add_vertex(3, 5.0d0)   ! F
  call g%add_vertex(4, 7.0d0)   ! G
  call g%add_vertex(5, 9.0d0)   ! A
  call g%add_vertex(6, 11.0d0)  ! B

  ! Circle-of-fifths-ish edges weighted by tonal proximity
  call g%add_edge(0, 4, 3.0d0)  ! C-G
  call g%add_edge(0, 2, 2.0d0)  ! C-E
  call g%add_edge(4, 1, 1.5d0)  ! G-D
  call g%add_edge(4, 5, 2.0d0)  ! G-A
  call g%add_edge(2, 5, 1.5d0)  ! E-A
  call g%add_edge(1, 5, 2.5d0)  ! D-A
  call g%add_edge(3, 0, 2.0d0)  ! F-C
  call g%add_edge(3, 6, 1.0d0)  ! F-B (tritone, weak)
  call g%add_edge(6, 2, 1.5d0)  ! B-E

  if (g%n_edges == 9) then
    print '(a)', '  PASS: n_edges = 9'
    pass_count = pass_count + 1
  else
    print '(a,i0)', '  FAIL: n_edges = ', g%n_edges
    fail_count = fail_count + 1
  end if

  ! --- Test 2: Laplacian construction ---
  print '(a)', 'Test 2: Laplacian construction... '
  block
    type(LaplacianMatrix) :: lap
    lap = build_laplacian(g, .false.)
    if (.not. allocated(lap%values)) then
      print '(a)', '  FAIL: Laplacian not allocated'
      fail_count = fail_count + 1
    else
      ! Row sums of Laplacian should be ~0
      do i = 1, 7
        if (abs(sum(lap%values(i, :))) > tolerance) then
          print '(a,i0,a,es12.4)', '  FAIL: row ', i, ' sum = ', sum(lap%values(i, :))
          fail_count = fail_count + 1
          exit
        end if
      end do
      if (i > 7) then
        print '(a)', '  PASS: all row sums = 0'
        pass_count = pass_count + 1
      end if
    end if
    call laplacian_free(lap)
  end block

  ! --- Test 3: Eigendecomposition ---
  print '(a)', 'Test 3: Eigendecomposition (LAPACK)... '
  block
    type(LaplacianMatrix) :: lap
    type(EigenResult)     :: eig
    lap = build_laplacian(g, .false.)
    eig = eigendecompose(lap%values, 7)
    if (.not. allocated(eig%eigenvalues)) then
      print '(a)', '  FAIL: eigenvalues not allocated'
      fail_count = fail_count + 1
    else
      ! First eigenvalue should be ~0
      if (abs(eig%eigenvalues(1)) < 1.0d-8) then
        print '(a,es12.4)', '  PASS: λ₁ ≈ 0 (', eig%eigenvalues(1)
        pass_count = pass_count + 1
      else
        print '(a,es12.4)', '  FAIL: λ₁ = ', eig%eigenvalues(1)
        fail_count = fail_count + 1
      end if
      ! Eigenvalues should be sorted ascending
      if (all(eig%eigenvalues(2:) >= eig%eigenvalues(:6) - tolerance)) then
        print '(a)', '  PASS: eigenvalues sorted ascending'
        pass_count = pass_count + 1
      else
        print '(a)', '  FAIL: eigenvalues not sorted'
        fail_count = fail_count + 1
      end if
    end if
    call eigen_free(eig)
    call laplacian_free(lap)
  end block

  ! --- Test 4: Full conservation analysis ---
  print '(a)', 'Test 4: Full conservation analysis... '
  rpt = cs_analyze(g)
  if (rpt%n_ratios /= 7) then
    print '(a,i0)', '  FAIL: n_ratios = ', rpt%n_ratios
    fail_count = fail_count + 1
  else
    print '(a)', '  PASS: n_ratios = 7'
    pass_count = pass_count + 1
  end if

  if (rpt%spectral_gap > 0.0d0) then
    print '(a,f8.4)', '  PASS: spectral gap = ', rpt%spectral_gap
    pass_count = pass_count + 1
  else
    print '(a)', '  FAIL: spectral gap ≤ 0'
    fail_count = fail_count + 1
  end if

  print '(a,f8.4)', '  Cheeger constant = ', rpt%cheeger_constant

  ! Print eigenvalues
  print '(a)', ''
  print '(a)', '  Eigenvalues:'
  do i = 1, 7
    print '(a,i1,a,f12.6)', '    λ_', i, ' = ', rpt%ratios(i)%eigenvalue
  end do

  call report_free(rpt)

  ! --- Test 5: Tracker ---
  print '(a)', ''
  print '(a)', 'Test 5: Anomaly tracker... '
  trk = tracker_create(5)

  ! Feed nominal values
  do i = 1, 5
    status = tracker_feed(trk, dble(i) * 1.0d0)
  end do
  if (.not. trk%baseline_set) then
    print '(a)', '  FAIL: baseline not set after filling window'
    fail_count = fail_count + 1
  else
    print '(a)', '  PASS: baseline established'
    pass_count = pass_count + 1
  end if

  ! Feed nominal again
  status = tracker_feed(trk, 5.0d0)
  if (status == 0) then
    print '(a)', '  PASS: nominal observation → status 0'
    pass_count = pass_count + 1
  else
    print '(a,i0)', '  FAIL: expected 0, got ', status
    fail_count = fail_count + 1
  end if

  ! Feed anomalous value
  status = tracker_feed(trk, 100.0d0)
  if (status >= 1) then
    print '(a,i0)', '  PASS: anomalous → status ', status
    pass_count = pass_count + 1
  else
    print '(a)', '  FAIL: expected ≥1 for anomalous'
    fail_count = fail_count + 1
  end if

  call tracker_free(trk)

  ! --- Test 6: Attributes helper ---
  print '(a)', 'Test 6: Attributes array... '
  block
    double precision, allocatable :: attrs(:)
    attrs = g%attributes()
    if (size(attrs) == 7 .and. abs(attrs(4) - 5.0d0) < tolerance) then
      print '(a)', '  PASS: attributes() correct'
      pass_count = pass_count + 1
    else
      print '(a)', '  FAIL: attributes() incorrect'
      fail_count = fail_count + 1
    end if
    deallocate(attrs)
  end block

  ! --- Cleanup ---
  call tension_graph_free(g)

  ! --- Summary ---
  print '(a)', ''
  print '(a,i0,a,i0,a)', '=== Results: ', pass_count, ' passed, ', fail_count, ' failed ==='
  if (fail_count > 0) then
    print '(a)', 'SOME TESTS FAILED'
    stop 1
  else
    print '(a)', 'ALL TESTS PASSED'
  end if

end program test_chords
