#!/usr/bin/env perl
# Join NAIVE: char-by-char CSV state machine over the whole file, then a
# linear scan of the region table for every record. The snail.
use strict; use warnings;
my ($rec_f, $reg_f) = @ARGV;
open my $rf, '<', $reg_f or die $!; my @regions; <$rf>;
while (<$rf>) { chomp; s/\r$//; my ($id, $name) = split /,/, $_, 2; push @regions, [$id, $name] }
open my $fh, '<', $rec_f or die $!; local $/; my $data = <$fh>; close $fh;
my @rows; my @field; my $cur = ''; my $quoted = 0;
my @chars = split //, $data;
for (my $i = 0; $i < @chars; $i++) {
  my $c = $chars[$i];
  if ($quoted) {
    if ($c eq '"') { if (($chars[$i+1]//'') eq '"') { $cur .= '"'; $i++ } else { $quoted = 0 } }
    else { $cur .= $c }
  } elsif ($c eq '"') { $quoted = 1 }
  elsif ($c eq ',') { push @field, $cur; $cur = '' }
  elsif ($c eq "\n") { $cur =~ s/\r$//; push @field, $cur; $cur = '';
                       push @rows, [@field]; @field = () }
  else { $cur .= $c }
}
shift @rows;  # header
my %agg;
for my $row (@rows) {
  my (undef, $rid, $amount) = @$row;
  my $name = '?';
  for my $r (@regions) { if ($r->[0] == $rid) { $name = $r->[1]; last } }
  my $e = $agg{$rid} ||= [$name, 0, 0]; $e->[1]++; $e->[2] += $amount;
}
for my $rid (sort { $a <=> $b } keys %agg) {
  my ($name, $count, $total) = @{$agg{$rid}};
  print "$rid $name $count $total\n";
}
