classdef NumericalMethodsApp < handle
    properties
        %theme
        BG = [248 240 255]/255;          
        CARD = [255 255 255]/255;        
        BTN = [219 112 219]/255;        
        BTN_HOVER = [199 92 199]/255;   
        TEXT = [0 0 0];                  
        ENTRY = [245 225 250]/255;       
        ACCENT = [186 104 200]/255;      
        SIDEBAR = [230 215 250]/255;     
       
        fig
        sidebar
        mainPanel
        sidebarButtonsPanel
    end
    methods
        
        %constructor
        function app = NumericalMethodsApp()
            app.fig = uifigure( ...
                'Name', 'Numericals', ...
                'Position', [100 100 1280 720], ...
                'Color', app.BG);

            %sidebar
            app.sidebar = uipanel(app.fig, ...
                'Position', [1 1 230 720], ...
                'BackgroundColor', app.SIDEBAR);
            uilabel(app.sidebar, ...
                'Text', 'NUMERICALS', ...
                'FontSize', 28, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...  
                'Position', [25 650 200 40]);
            app.sidebarButtonsPanel = uipanel(app.sidebar, ...
                'Position', [10 200 210 400], ...
                'BackgroundColor', app.SIDEBAR, ...
                'BorderType', 'none');
            
            %main panel
            app.mainPanel = uipanel(app.fig, ...
                'Position', [231 1 1049 720], ...
                'BackgroundColor', app.BG);
            app.showWelcome();
        end
       
        function clearMain(app)
            delete(app.mainPanel.Children);
        end
       
        function loadSidebarMenu(app)
            delete(app.sidebarButtonsPanel.Children);
            menu = {
                'Home', @() app.showSelectionPage();
                'Root Finding', @() app.showRootMenu();
                'Matrices', @() app.showMatrixMenu();
            };
            y = 330;
            for i = 1:size(menu,1)
                uibutton(app.sidebarButtonsPanel, ...
                    'Text', menu{i,1}, ...
                    'Position', [10 y 190 45], ...
                    'BackgroundColor', app.BTN, ...
                    'FontColor', app.TEXT, ...   
                    'FontSize', 15, ...
                    'FontWeight', 'bold', ...
                    'ButtonPushedFcn', @(btn,event) menu{i,2}());
                y = y - 60;
            end
        end
        %parse
        function func = parseFunction(app, expr)
            expr = strrep(expr, '^', '.^');
            func = str2func(['@(x)' expr]);
        end
        
        function table = createTable(app, parent, columns)
        table = uitable(parent, ...
            'Position', [20 180 980 340], ...
            'ColumnName', columns, ...
            'FontSize', 11);
        end
        
        %popup
        function popupGraph(app, func, roots)
        popup = uifigure( ...
            'Name', 'Function Graph', ...
            'Position', [150 150 950 600], ...
            'Color', app.BG);
        
        ax = uiaxes(popup, ...
            'Position', [50 50 850 500], ...
            'BackgroundColor', [1 1 1], ...
            'XColor', app.TEXT, ...             
            'YColor', app.TEXT);                
            x = linspace(-20,20,2000);
            try
                y = func(x);
                plot(ax, x, y, 'LineWidth', 3);
                hold(ax, 'on');
                yline(ax, 0, 'k', 'LineWidth', 1.5);
                xline(ax, 0, 'k', 'LineWidth', 1.5);
                if ~isempty(roots)
                    for i = 1:length(roots)
                        try
                            scatter(ax, roots(i), func(roots(i)), 80, 'filled');

                            text(ax, ...
                                roots(i), ...
                                func(roots(i)), ...
                                ['  Root = ' num2str(roots(i), '%.6f')], ...
                                'FontSize', 11, ...
                                'FontWeight', 'bold', ...
                                'Color', 'red');
                        catch
                        end
                    end
                end
                grid(ax, 'on');
                title(ax, 'Function Graph', ...
                    'FontSize', 16, ...
                    'FontWeight', 'bold', ...
                    'Color', app.TEXT);         
            catch ME
                uialert(popup, ME.message, 'Graph Error');
            end
        end
        
        %welcome page
        function showWelcome(app)
            app.clearMain();
            uilabel(app.mainPanel, ...
                'Text', 'Welcome!!', ...
                'FontSize', 40, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...      
                'Position', [250 500 600 60]);

            uibutton(app.mainPanel, ...
                'Text', 'Proceed', ...
                'Position', [400 350 220 55], ...
                'BackgroundColor', app.BTN, ...
                'FontColor', app.TEXT, ...      
                'FontSize', 20, ...
                'FontWeight', 'bold', ...
                'ButtonPushedFcn', ...
                @(btn,event) app.proceedAction());
        end
       
        function proceedAction(app)
            app.loadSidebarMenu();
            app.showSelectionPage();
        end
        
        %selection page
        function showSelectionPage(app)
            app.clearMain();
            uilabel(app.mainPanel, ...
                'Text', 'Choose a Category', ...
                'FontSize', 35, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...      
                'Position', [300 500 500 50]);
            uilabel(app.mainPanel, ...
                'Text', ...
                '"The essence of mathematics is not to make simple things complicated, but to make complicated things simple."', ...
                'FontSize', 20, ...
                'FontColor', app.TEXT, ...      
                'Position', [80 400 900 40]);
        end
        
        %root menu
        function showRootMenu(app)
            app.clearMain();
            uilabel(app.mainPanel, ...
                'Text', 'Root Finding Methods', ...
                'FontSize', 30, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...      
                'Position', [300 620 400 40]);
            methods = {
                'Incremental Method', @() app.showIncremental();
                'Bisection Method', @() app.showBisection();
                'False Position', @() app.showFalsePosition();
                'Newton Raphson', @() app.showNewton();
                'Secant Method', @() app.showSecant();
            };
            y = 520;
            for i = 1:size(methods,1)
                uibutton(app.mainPanel, ...
                    'Text', methods{i,1}, ...
                    'Position', [300 y 400 55], ...
                    'BackgroundColor', app.BTN, ...
                    'FontColor', app.TEXT, ...   
                    'FontSize', 18, ...
                    'FontWeight', 'bold', ...
                    'ButtonPushedFcn', ...
                    @(btn,event) methods{i,2}());
                y = y - 80;
            end
        end
        
        %matrix menu
        function showMatrixMenu(app)
            app.clearMain();
            uilabel(app.mainPanel, ...
                'Text', 'Matrix Operations', ...
                'FontSize', 30, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...      
                'Position', [320 620 400 40]);
            operations = {
                '1. Matrix Addition', 'addition';
                '2. Matrix Multiplication', 'multiplication';
                '3. Adjoint Matrix', 'adjoint';
                '4. Inverse Matrix', 'inverse';
                '5. Determinants', 'determinant';
                '6. Power of Matrix', 'power';
                '7. Matrix Equations', 'equations';
                '8. Transpose of Matrix', 'transpose';
            };
            y = 540;
            for i = 1:size(operations,1)
                uibutton(app.mainPanel, ...
                    'Text', operations{i,1}, ...
                    'Position', [300 y 450 50], ...
                    'BackgroundColor', [192 38 211]/255, ...
                    'FontColor', app.TEXT, ...   
                    'FontSize', 17, ...
                    'FontWeight', 'bold', ...
                    'ButtonPushedFcn', ...
                    @(btn,event) app.showMatrixOperation(operations{i,2}));
                y = y - 60;
            end
        end
        
        function showMatrixOperation(app, operation)
        
            app.clearMain();
        
            titles = struct( ...
                'addition', 'Matrix Addition', ...
                'multiplication', 'Matrix Multiplication', ...
                'adjoint', 'Adjoint Matrix', ...
                'inverse', 'Inverse Matrix', ...
                'determinant', 'Determinant', ...
                'power', 'Power of Matrix', ...
                'equations', 'Matrix Equations', ...
                'transpose', 'Transpose of Matrix');
        
            uilabel(app.mainPanel, ...
                'Text', titles.(operation), ...
                'FontSize', 32, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...
                'Position', [300 650 500 40]);
        
            uilabel(app.mainPanel, ...
                'Text', ...
                'Input Example: 1 2 3; 4 5 6; 7 8 9', ...
                'FontSize', 15, ...
                'FontColor', app.ACCENT, ...
                'Position', [250 620 500 20]);
        
            %matrix a
            uilabel(app.mainPanel, ...
                'Text', 'MATRIX A', ...
                'FontSize', 18, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...
                'Position', [80 540 150 30]);
        
            matrixA = uitextarea(app.mainPanel, ...
                'Position', [60 370 320 150], ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT);
        
            %matrix b
            matrixB = [];
        
            if ismember(operation, ...
                    {'addition','multiplication','equations'})
        
                uilabel(app.mainPanel, ...
                    'Text', 'MATRIX B', ...
                    'FontSize', 18, ...
                    'FontWeight', 'bold', ...
                    'FontColor', app.TEXT, ...
                    'Position', [450 540 150 30]);
        
                matrixB = uitextarea(app.mainPanel, ...
                    'Position', [430 370 320 150], ...
                    'BackgroundColor', app.ENTRY, ...
                    'FontColor', app.TEXT);
            end
        
            %equation 
            equationType = [];
        
            if strcmp(operation, 'equations')
        
                equationType = uidropdown(app.mainPanel, ...
                    'Items', {'AX = B', 'XA = B'}, ...
                    'Position', [400 320 150 35], ...
                    'BackgroundColor', app.ENTRY);
            end
        
            %power
            powerEntry = [];
        
            if strcmp(operation, 'power')
        
                powerEntry = uieditfield(app.mainPanel, ...
                    'numeric', ...
                    'Position', [390 320 250 40], ...
                    'BackgroundColor', app.ENTRY, ...
                    'FontColor', app.TEXT);
            end
        
            %result
            uilabel(app.mainPanel, ...
                'Text', 'RESULT', ...
                'FontSize', 20, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...
                'Position', [420 270 150 30]);
        
            resultBox = uitextarea(app.mainPanel, ...
                'Position', [180 60 560 190], ...
                'Editable', 'off', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT);
        
            %solve button
            uibutton(app.mainPanel, ...
                'Text', 'SOLVE', ...
                'Position', [800 80 170 150], ...
                'BackgroundColor', app.BTN, ...
                'FontColor', app.TEXT, ...
                'FontSize', 18, ...
                'FontWeight', 'bold', ...
                'ButtonPushedFcn', ...
                @(btn,event) solveMatrix());
        
            %solve matrix
            function solveMatrix()
        
                try
        
                    A = parseMatrix(matrixA.Value);
        
                    if ~isempty(matrixB)
                        B = parseMatrix(matrixB.Value);
                    end
        
                    switch operation
        
                        case 'addition'
        
                            result = A + B;
        
                        case 'multiplication'
        
                            result = A * B;
        
                        case 'adjoint'
        
                            if size(A,1) ~= size(A,2)
                                error('Adjoint only works for square matrices.');
                            end
        
                            n = size(A,1);
                            cof = zeros(n);
        
                            for i = 1:n
                                for j = 1:n
        
                                    minor = A;
                                    minor(i,:) = [];
                                    minor(:,j) = [];
        
                                    cof(i,j) = ((-1)^(i+j)) * det(minor);
        
                                end
                            end
        
                            result = cof';
        
                        case 'inverse'
        
                            if size(A,1) ~= size(A,2)
                                error('Inverse only works for square matrices.');
                            end
        
                            if abs(det(A)) < 1e-10
                                error('Matrix is not invertible.');
                            end
        
                            result = inv(A);
        
                        case 'determinant'
        
                            result = det(A);
        
                        case 'power'
        
                            result = A ^ powerEntry.Value;
        
                        case 'transpose'
        
                            result = A';
        
                        case 'equations'
        
                            if size(A,1) ~= size(A,2)
                                error('A must be square.');
                            end
        
                            detA = det(A);
        
                            eq = equationType.Value;
        
                            if abs(detA) > 1e-10
        
                                Ainv = inv(A);
        
                                if strcmp(eq, 'AX = B')
        
                                    result = Ainv * B;
        
                                else
        
                                    result = B * Ainv;
        
                                end
        
                                result = round(result,6);
                                result(abs(result)<1e-10)=0;
        
                                formatted = {};
                                formatted{end+1} = ...
                                    sprintf('det(A) = %.6f', detA);
        
                                formatted{end+1} = ' ';
                                formatted{end+1} = ...
                                    'System is CONSISTENT';
        
                                formatted{end+1} = ...
                                    'Unique Solution Exists';
        
                                formatted{end+1} = ' ';
                                formatted{end+1} = 'X =';
        
                                rows = size(result,1);
        
                                for r = 1:rows
        
                                    rowText = '';
        
                                    for c = 1:size(result,2)
        
                                        rowText = strcat( ...
                                            rowText, ...
                                            sprintf('%10.6g', result(r,c)));
        
                                    end
        
                                    formatted{end+1} = rowText;
        
                                end
        
                                resultBox.Value = formatted;
                                return;
        
                            else
        
                                adjA = det(A) * transpose(pinv(A));
        
                                if strcmp(eq,'AX = B')
                                    product = adjA * B;
                                    condText = '(adj A)B';
                                else
                                    product = B * adjA;
                                    condText = 'B(adj A)';
                                end
        
                                formatted = {};
                                formatted{end+1} = 'det(A) = 0';
                                formatted{end+1} = ' ';
        
                                if any(abs(product(:)) > 1e-10)
        
                                    formatted{end+1} = ...
                                        'System is INCONSISTENT';
        
                                    formatted{end+1} = ...
                                        'No Solution Exists';
        
                                    formatted{end+1} = ' ';
                                    formatted{end+1} = ...
                                        [condText ' ≠ 0'];
        
                                else
        
                                    formatted{end+1} = ...
                                        [condText ' = 0'];
        
                                    formatted{end+1} = ' ';
                                    formatted{end+1} = ...
                                        'System may have:';
        
                                    formatted{end+1} = ...
                                        '• Infinite Solutions';
        
                                    formatted{end+1} = 'OR';
                                    formatted{end+1} = ...
                                        '• No Solution';
        
                                end
        
                                resultBox.Value = formatted;
                                return;
                            end
                    end
        
                    %result format
                    rounded = round(result,6);
                    rounded(abs(rounded)<1e-10)=0;
        
                    if isscalar(rounded)
        
                        formatted = ...
                            {sprintf('%g', rounded)};
        
                    else
        
                        formatted = {};
        
                        rows = size(rounded,1);
        
                        for r = 1:rows
        
                            rowText = '';
        
                            for c = 1:size(rounded,2)
        
                                rowText = strcat( ...
                                    rowText, ...
                                    sprintf('%10.6g', rounded(r,c)));
        
                            end
        
                            if r == 1
        
                                formatted{end+1} = ...
                                    ['⎡' rowText ' ⎤'];
        
                            elseif r == rows
        
                                formatted{end+1} = ...
                                    ['⎣' rowText ' ⎦'];
        
                            else
        
                                formatted{end+1} = ...
                                    ['⎢' rowText ' ⎥'];
        
                            end
                        end
                    end
        
                    resultBox.Value = formatted;
        
                catch ME
        
                    uialert(app.fig, ME.message, 'Matrix Error');
        
                end
            end
        
            %parse
            function matrix = parseMatrix(textLines)
        
                text = strjoin(textLines);
        
                rows = split(text, ';');
        
                matrix = [];
        
                for i = 1:length(rows)
        
                    row = strtrim(rows{i});
        
                    if ~isempty(row)
        
                        nums = str2num(row); 
        
                        matrix = [matrix; nums];
        
                    end
                end
            end
        end

        %incremental
        function showIncremental(app)
        
            app.clearMain();
        
            uilabel(app.mainPanel, ...
                'Text', 'Incremental Method', ...
                'FontSize', 30, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...
                'Position', [320 650 400 40]);
        
            uilabel(app.mainPanel, ...
                'Text', 'f(x):', ...
                'FontColor', app.TEXT, ...
                'Position', [30 590 50 30]);
        
            funcEntry = uieditfield(app.mainPanel, ...
                'text', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [70 590 300 30]);
        
            uilabel(app.mainPanel, ...
                'Text', 'xl:', ...
                'FontColor', app.TEXT, ...
                'Position', [390 590 40 30]);
        
            xlEntry = uieditfield(app.mainPanel, ...
                'numeric', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [430 590 120 30]);
        
            uilabel(app.mainPanel, ...
                'Text', 'delta x:', ...
                'FontColor', app.TEXT, ...
                'Position', [580 590 70 30]);
        
            dxEntry = uieditfield(app.mainPanel, ...
                'numeric', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [650 590 120 30]);
        
            columns = {
                'Iter','xl','delta x','xu', ...
                'f(xl)','f(xu)','f(xl).f(xu)','Remark'
            };
        
            table = app.createTable(app.mainPanel, columns);
        
            uibutton(app.mainPanel, ...
                'Text', 'Solve', ...
                'Position', [820 585 120 40], ...
                'BackgroundColor', app.BTN, ...
                'FontColor', app.TEXT, ...
                'ButtonPushedFcn', ...
                @(btn,event) solve());
        
            function solve()
        
                func = app.parseFunction(funcEntry.Value);
        
                xl = xlEntry.Value;
                dx = dxEntry.Value;
        
                roots = [];
                data = {};
        
                iteration = 1;
        
                while iteration <= 20
        
                    xu = xl + dx;
        
                    fxl = func(xl);
                    fxu = func(xu);
        
                    prod = fxl * fxu;
        
                    if prod > 0
        
                        remark = 'Go to next interval';
        
                    elseif prod < 0
        
                        remark = ...
                        'Revert back to xl & consider smaller interval';
        
                    else
        
                        remark = 'Exact root found';
        
                    end
        
                    data(end+1,:) = {
                        iteration,
                        round(xl,6),
                        round(dx,6),
                        round(xu,6),
                        round(fxl,6),
                        round(fxu,6),
                        round(prod,6),
                        remark
                    };
        
                    roots = xl;
        
                    if prod > 0
        
                        xl = xu;
        
                    elseif prod < 0
        
                        dx = dx / 10;
        
                    else
        
                        break;
        
                    end
        
                    iteration = iteration + 1;
        
                end
        
                table.Data = data;
        
                app.popupGraph(func, roots);
        
            end
        end
        
        %bisection
        function showBisection(app)
        
            app.clearMain();
        
            uilabel(app.mainPanel, ...
                'Text', 'Bisection Method', ...
                'FontSize', 30, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...
                'Position', [320 650 400 40]);
        
            uilabel(app.mainPanel, ...
                'Text', 'f(x):', ...
                'FontColor', app.TEXT, ...
                'Position', [30 590 50 30]);
        
            funcEntry = uieditfield(app.mainPanel, ...
                'text', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [70 590 300 30]);
        
            uilabel(app.mainPanel, ...
                'Text', 'xl:', ...
                'FontColor', app.TEXT, ...
                'Position', [390 590 40 30]);
        
            xlEntry = uieditfield(app.mainPanel, ...
                'numeric', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [430 590 120 30]);
        
            uilabel(app.mainPanel, ...
                'Text', 'xu:', ...
                'FontColor', app.TEXT, ...
                'Position', [580 590 40 30]);
        
            xuEntry = uieditfield(app.mainPanel, ...
                'numeric', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [620 590 120 30]);
        
            columns = {
                'Iter','xl','xr','xu','f(xl)','f(xr)','Ea'
            };
        
            table = app.createTable(app.mainPanel, columns);
        
            uibutton(app.mainPanel, ...
                'Text', 'Solve', ...
                'Position', [820 585 120 40], ...
                'BackgroundColor', app.BTN, ...
                'FontColor', app.TEXT, ...
                'ButtonPushedFcn', ...
                @(btn,event) solve());
        
            function solve()
        
                func = app.parseFunction(funcEntry.Value);
        
                xl = xlEntry.Value;
                xu = xuEntry.Value;
        
                xr_old = [];
        
                roots = [];
                data = {};
        
                for i = 1:20
        
                    xr = (xl + xu)/2;
        
                    fxl = func(xl);
                    fxr = func(xr);
        
                    if isempty(xr_old)
        
                        ea = 'None';
        
                    else
        
                        ea = abs((xr - xr_old)/xr) * 100;
                        ea = round(ea,6);
        
                    end
        
                    if fxl * fxr < 0
        
                        xu = xr;
        
                    else
        
                        xl = xr;
        
                    end
        
                    data(end+1,:) = {
                        i,
                        round(xl,6),
                        round(xr,6),
                        round(xu,6),
                        round(fxl,6),
                        round(fxr,6),
                        ea
                    };
        
                    xr_old = xr;
        
                    roots = xr;
        
                    if isnumeric(ea) && ea < 0.001
                        break;
                    end
        
                end
        
                table.Data = data;
        
                app.popupGraph(func, roots);
        
            end
        end

        %false position
        function showFalsePosition(app)
        
            app.clearMain();
        
            uilabel(app.mainPanel, ...
                'Text', 'False Position Method', ...
                'FontSize', 30, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...
                'Position', [300 650 400 40]);
        
            uilabel(app.mainPanel, ...
                'Text', 'f(x):', ...
                'FontColor', app.TEXT, ...
                'Position', [30 590 50 30]);
        
            funcEntry = uieditfield(app.mainPanel, ...
                'text', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [70 590 300 30]);
        
            uilabel(app.mainPanel, ...
                'Text', 'xl:', ...
                'FontColor', app.TEXT, ...
                'Position', [390 590 40 30]);
        
            xlEntry = uieditfield(app.mainPanel, ...
                'numeric', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [430 590 120 30]);
        
            uilabel(app.mainPanel, ...
                'Text', 'xu:', ...
                'FontColor', app.TEXT, ...
                'Position', [580 590 40 30]);
        
            xuEntry = uieditfield(app.mainPanel, ...
                'numeric', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [620 590 120 30]);
        
            columns = {
                'Iter','xl','xu','xr','Ea', ...
                'f(xl)','f(xu)','f(xr)','Condition'
            };
        
            table = app.createTable(app.mainPanel, columns);
        
            uibutton(app.mainPanel, ...
                'Text', 'Solve', ...
                'Position', [820 585 120 40], ...
                'BackgroundColor', app.BTN, ...
                'FontColor', app.TEXT, ...
                'ButtonPushedFcn', ...
                @(btn,event) solve());
        
            function solve()
        
                func = app.parseFunction(funcEntry.Value);
        
                xl = xlEntry.Value;
                xu = xuEntry.Value;
        
                xr_old = [];
        
                roots = [];
                data = {};
        
                for i = 1:50
        
                    fxl = func(xl);
                    fxu = func(xu);
        
                    xr = xu - ((fxu * (xl - xu)) / (fxl - fxu));
        
                    fxr = func(xr);
        
                    if isempty(xr_old)
        
                        ea = 'None';
        
                    else
        
                        ea = abs((xr - xr_old)/xr) * 100;
                        ea = round(ea,6);
        
                    end
        
                    prod = fxl * fxr;
        
                    if prod < 0
        
                        cond = '<0 | xu = xr';
                        xu = xr;
        
                    else
        
                        cond = '>0 | xr = xu';
                        xl = xr;
        
                    end
        
                    data(end+1,:) = {
                        i,
                        round(xl,6),
                        round(xu,6),
                        round(xr,6),
                        ea,
                        round(fxl,6),
                        round(fxu,6),
                        round(fxr,6),
                        cond
                    };
        
                    xr_old = xr;
        
                    roots = xr;
        
                    if isnumeric(ea) && ea < 0.001
                        break;
                    end
        
                end
        
                table.Data = data;
        
                app.popupGraph(func, roots);
        
            end
        end

        %newton raphson
        function showNewton(app)
        
            app.clearMain();
        
            uilabel(app.mainPanel, ...
                'Text', 'Newton Raphson Method', ...
                'FontSize', 30, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...
                'Position', [280 650 450 40]);
        
            uilabel(app.mainPanel, ...
                'Text', 'f(x):', ...
                'FontColor', app.TEXT, ...
                'Position', [30 590 50 30]);
        
            funcEntry = uieditfield(app.mainPanel, ...
                'text', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [70 590 300 30]);
        
            uilabel(app.mainPanel, ...
                'Text', 'xi:', ...
                'FontColor', app.TEXT, ...
                'Position', [390 590 40 30]);
        
            xiEntry = uieditfield(app.mainPanel, ...
                'numeric', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [430 590 120 30]);
        
            columns = {
                'Iter','xi','Ea','f(x)','f''(x)'
            };
        
            table = app.createTable(app.mainPanel, columns);
        
            uibutton(app.mainPanel, ...
                'Text', 'Solve', ...
                'Position', [820 585 120 40], ...
                'BackgroundColor', app.BTN, ...
                'FontColor', app.TEXT, ...
                'ButtonPushedFcn', ...
                @(btn,event) solve());
        
            function solve()
        
                x = sym('x');
        
                expr = str2sym(funcEntry.Value);
        
                f = matlabFunction(expr);
        
                derivative = diff(expr, x);
        
                df = matlabFunction(derivative, 'Vars', x);
        
                xi = xiEntry.Value;
        
                xi_old = [];
        
                roots = [];
                data = {};
        
                for i = 1:50
        
                    fxi = f(xi);
                    dfxi = df(xi);
        
                    if dfxi == 0
                        error('Derivative became zero.');
                    end
        
                    if isempty(xi_old)
        
                        ea = NaN;
        
                    else
        
                        ea = abs((xi - xi_old)/xi) * 100;
                        ea = round(ea,6);
        
                    end
        
                    data(end+1,:) = {
                        i,
                        round(xi,6),
                        ea,
                        round(fxi,6),
                        round(dfxi,6)
                    };
        
                    xi_new = xi - (fxi / dfxi);
        
                    xi_old = xi;
        
                    xi = xi_new;
        
                    roots = xi;
        
                    if ~isnan(ea) && ea < 0.001
                    break;
                end
        
                end
        
                table.Data = data;
        
                app.popupGraph(f, roots);
        
            end
        end

        %secant
        function showSecant(app)
        
            app.clearMain();
        
            uilabel(app.mainPanel, ...
                'Text', 'Secant Method', ...
                'FontSize', 30, ...
                'FontWeight', 'bold', ...
                'FontColor', app.TEXT, ...
                'Position', [320 650 400 40]);
        
            uilabel(app.mainPanel, ...
                'Text', 'f(x):', ...
                'FontColor', app.TEXT, ...
                'Position', [30 590 50 30]);
        
            funcEntry = uieditfield(app.mainPanel, ...
                'text', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [70 590 300 30]);
        
            uilabel(app.mainPanel, ...
                'Text', 'x0:', ...
                'FontColor', app.TEXT, ...
                'Position', [390 590 40 30]);
        
            x0Entry = uieditfield(app.mainPanel, ...
                'numeric', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [430 590 120 30]);
        
            uilabel(app.mainPanel, ...
                'Text', 'x1:', ...
                'FontColor', app.TEXT, ...
                'Position', [580 590 40 30]);
        
            x1Entry = uieditfield(app.mainPanel, ...
                'numeric', ...
                'BackgroundColor', app.ENTRY, ...
                'FontColor', app.TEXT, ...
                'Position', [620 590 120 30]);
        
            columns = {
                'Iter','xi-1','xi','xi+1','Ea', ...
                'f(xi-1)','f(xi)','f(xi+1)'
            };
        
            table = app.createTable(app.mainPanel, columns);
        
            uibutton(app.mainPanel, ...
                'Text', 'Solve', ...
                'Position', [820 585 120 40], ...
                'BackgroundColor', app.BTN, ...
                'FontColor', app.TEXT, ...
                'ButtonPushedFcn', ...
                @(btn,event) solve());
        
            function solve()
        
                func = app.parseFunction(funcEntry.Value);
        
                x0 = x0Entry.Value;
                x1 = x1Entry.Value;
        
                roots = [];
                data = {};
        
                for i = 1:50
        
                    fx0 = func(x0);
                    fx1 = func(x1);
        
                    den = fx0 - fx1;
                    
                    if abs(den) < 1e-10
                        error('Secant method failed: denominator too small.');
                    end
                    x2 = x1 - fx1 * (x0 - x1) / den;
        
                    fx2 = func(x2);
        
                    if i == 1
                        ea = NaN;
                    else
                        if abs(x2) < 1e-10
                            ea = NaN;
                        else
                            ea = abs((x2 - x1)/x2) * 100;
                            ea = round(ea,6);
                        end
                    end
        
                    data(end+1,:) = {
                        i,
                        round(x0,6),
                        round(x1,6),
                        round(x2,6),
                        ea,
                        round(fx0,6),
                        round(fx1,6),
                        round(fx2,6)
                    };
        
                    x0 = x1;
                    x1 = x2;
        
                    roots = x2;
        
                if ~isnan(ea) && ea < 0.001
                    break;
                end
        
                end
        
                table.Data = data;
        
                app.popupGraph(func, roots);
        
            end
        end
    end
end