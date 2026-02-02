// ========== TIC TAC TOE - PURE FRONTEND GAME ==========

document.addEventListener('DOMContentLoaded', function() {
    // Game state
    let board = ['-', '-', '-', '-', '-', '-', '-', '-', '-'];
    let gameOver = false;
    let gameResult = null;
    
    // Load stats from localStorage
    let stats = JSON.parse(sessionStorage.getItem('tictactoe_stats')) || {
        wins: 0,
        losses: 0,
        draws: 0
    };
    
    // DOM elements
    const cells = document.querySelectorAll('.cell');
    const gameStatusDiv = document.getElementById('gameStatus');
    const winsEl = document.getElementById('wins');
    const lossesEl = document.getElementById('losses');
    const drawsEl = document.getElementById('draws');
    const ki =  document.getElementById('ki');
    const parsedKi = Number(
        ki.outerText.slice(3).replace(/\./g, '')
    )
    let dragon_ball_ki = Number.isNaN(parsedKi)
    ? 500000000
    : parsedKi

       
    // Initialize
    updateStatsDisplay();
    initializeGame();
    
    // ========== GAME LOGIC ==========
    
    function initializeGame() {
        cells.forEach((cell, index) => {
            cell.textContent = '';
            cell.classList.remove('✨', '🐉', 'disabled');
            cell.addEventListener('click', () => handleCellClick(index));
        });
        updateBoardDisplay();
    }
    
    function handleCellClick(index) {
        if (gameOver || board[index] !== '-') {
            return;
        }
        
        // Player move (O)
        board[index] = '🐉';
        updateBoardDisplay();
        
        // Check if player won
        if (checkWinner('🐉')) {
            gameOver = true;
            gameResult = 'win';
            showGameResult('win');
            stats.wins++;
            saveStats();
            return;
        }
        
        // Check for draw
        if (isBoardFull()) {
            gameOver = true;
            gameResult = 'tie';
            showGameResult('tie');
            stats.draws++;
            saveStats();
            return;
        }
        
        // Computer move (X) - with small delay for better UX
        setTimeout(() => {
            const computerMove = getComputerMove();
            if (computerMove !== null) {
                board[computerMove] = '✨';
                updateBoardDisplay();
                
                // Check if computer won
                if (checkWinner('✨')) {
                    gameOver = true;
                    gameResult = 'lose';
                    showGameResult('lose');
                    stats.losses++;
                    saveStats();
                    return;
                }
                
                // Check for draw
                if (isBoardFull()) {
                    gameOver = true;
                    gameResult = 'tie';
                    showGameResult('tie');
                    stats.draws++;
                    saveStats();
                }
            }
        }, 500);
    }
    
    function checkWinner(player) {
        const winCombos = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8], // rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8], // columns
            [0, 4, 8], [2, 4, 6]              // diagonals
        ];
        
        return winCombos.some(combo =>
            combo.every(index => board[index] === player)
        );
    }
    
    function isBoardFull() {
        return !board.includes('-');
    }
    
    function getComputerMove() {
        const available = board.map((cell, i) => cell === '-' ? i : null).filter(i => i !== null);
        
        if (available.length === 0) return null;
        
        // Try to win
        for (let move of available) {
            const boardCopy = [...board];
            boardCopy[move] = '✨';
            if (checkWinnerForBoard(boardCopy, '✨')) return move;
        }
        
        // Try to block player only if ki card is high
        if( dragon_ball_ki >= 500000000) {
            console.log('hard_level');
            
            for (let move of available) {
                const boardCopy = [...board];
                boardCopy[move] = '🐉';
                if (checkWinnerForBoard(boardCopy, '🐉')) return move;
            } 
        }
        
        
        // Take center
        if (available.includes(4)) return 4;
        
        // Take corners
        const corners = [0, 2, 6, 8].filter(c => available.includes(c));
        if (corners.length > 0) return corners[Math.floor(Math.random() * corners.length)];
        
        // Random move
        return available[Math.floor(Math.random() * available.length)];
    }
    
    function checkWinnerForBoard(testBoard, player) {
        const winCombos = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ];
        
        return winCombos.some(combo =>
            combo.every(index => testBoard[index] === player)
        );
    }
    
    function updateBoardDisplay() {
        cells.forEach((cell, index) => {
            cell.textContent = board[index] === '-' ? '' : board[index].toUpperCase();
            cell.classList.remove('✨', '🐉');
            
            if (board[index] === '✨') {
                cell.classList.add('✨');
            } else if (board[index] === '🐉') {
                cell.classList.add('🐉');
            }
            
            cell.disabled = gameOver || board[index] !== '-';
        });
    }
    
    function showGameResult(result) {
        gameStatusDiv.style.display = 'block';
        
        if (result === 'win') {
            gameStatusDiv.textContent = '🎉 You Win! Congratulations!';
        } else if (result === 'lose') {
            gameStatusDiv.textContent = '😔 You Lose!';
        } else if (result === 'tie') {
            gameStatusDiv.textContent = '🤝 It\'s a Draw!';
        }
    }
    
    function updateStatsDisplay() {
        winsEl.textContent = stats.wins;
        lossesEl.textContent = stats.losses;
        drawsEl.textContent = stats.draws;
    }
    
    function saveStats() {
        sessionStorage.setItem('tictactoe_stats', JSON.stringify(stats));
        updateStatsDisplay();
    }
    
    // Make resetGame globally accessible
    window.resetGame = function() {
        board = ['-', '-', '-', '-', '-', '-', '-', '-', '-'];
        gameOver = false;
        gameResult = null;
        gameStatusDiv.style.display = 'none';
        initializeGame();
        window.location.reload()
    };
});