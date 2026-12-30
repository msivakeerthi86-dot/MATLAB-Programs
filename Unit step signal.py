clc;                  % Clear command window
clear all;             % Clear all variables
close all;             % Close all figure windows

disp('Unit Step Signal'); % Display message

N = input('Enter number of samples:'); % Get N from user

n = -N:1:N;             % Generate time samples from -N to N

x = [zeros(1,N) ones(1,N+1)]; % Generate unit step values

stem(n,x);              % Plot discrete-time signal

xlabel('Time');         % Label X-axis
ylabel('Amplitude');    % Label Y-axis
title('Unit Step Signal'); % Set graph title
